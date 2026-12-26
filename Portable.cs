using Zippencrypt;
using System.Text;

if (args.Length == 1 && args[0] is "-h" or "--help" || args.Length is < 1 or > 3)
{
    Console.WriteLine("znc 1.1.1 <file> [key [output]]");
    Console.WriteLine("Omit key for a hidden terminal prompt. .ZnC decrypts. Keep backups.");
    Console.WriteLine("Wrong keys and altered data are not detected.");
    return args.Length == 1 ? 0 : 2;
}

using var stop = new CancellationTokenSource();
Console.CancelKeyPress += (_, e) => { e.Cancel = true; stop.Cancel(); };
try
{
    string key;
    if (args.Length > 1)
        key = args[1];
    else
    {
        if (Console.IsInputRedirected)
            throw new IOException("A terminal is required for hidden entry.");
        Console.Error.Write("Key: ");
        var buffer = new StringBuilder();
        while (true)
        {
            stop.Token.ThrowIfCancellationRequested();
            if (!Console.KeyAvailable) { await Task.Delay(30, stop.Token); continue; }
            var k = Console.ReadKey(true);
            if (k.Key == ConsoleKey.Enter) break;
            if (k.Key == ConsoleKey.Escape) throw new OperationCanceledException();
            if (k.Key == ConsoleKey.Backspace)
            {
                if (buffer.Length > 0) buffer.Length--;
            }
            else if (!char.IsControl(k.KeyChar)) buffer.Append(k.KeyChar);
        }
        Console.Error.WriteLine();
        key = buffer.ToString();
        buffer.Clear();
    }
    var plan = await AutomaticFileCipher.ProcessAsync(args[0], key, args.ElementAtOrDefault(2),
        cancellationToken: stop.Token);
    Console.WriteLine((plan.Action == CipherAction.Encrypt ? "Encrypted: " : "Decrypted (unverified): ") + plan.OutputPath);
    return 0;
}
catch (OperationCanceledException) { Console.Error.WriteLine("Cancelled."); return 130; }
catch (Exception error) { Console.Error.WriteLine(error.Message); return 1; }
