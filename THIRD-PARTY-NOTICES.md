# PCG attribution

The PCG-XSH-RR 64/32 recurrence, permutation, seeding and bounded-rejection
algorithm are adapted from Melissa O'Neill's pcg-c-basic reference.

Copyright 2014 Melissa O'Neill <oneill@pcg-random.org>.
Licensed under the Apache License, Version 2.0.
The complete license is in `LICENSES/PCG-APACHE-2.0.txt`.

Reference: https://github.com/imneme/pcg-c-basic

Modifications: a C# implementation; deterministic string/key seed encoding;
suspended-main/temporary reset semantics; indexed raw access and advancement;
specified numeric conversion, byte packing, shuffling and snapshot protocol.

Neither this component nor its identifier claims endorsement by PCG's author.
Carry the attribution and license alongside reused source or binaries.
