# Phase B Experiment Report — 1-out-of-N Oblivious Transfer

## Objective
Demonstrate a 1-out-of-N OT flow where a receiver selects one item without explicitly sending the selected index.

## Protocol outline
1. Sender generates an RSA key pair and random offsets `x_0, ..., x_(N-1)`, then publishes the public key and offsets.
2. Receiver chooses index `i`, samples secret `k`, and sends `v = x_i + k^e (mod n)`.
3. Sender computes a candidate RSA root for each offset and masks each message with a hash-derived byte stream.
4. Receiver uses its secret `k` and selected index to recover the selected plaintext.

## Security model
This prototype illustrates the semi-honest setting. The request contains `v`, but does not explicitly include the chosen index. The receiver uses its private RSA-derived value to recover the selected message.

## Tests
- Selected item is recovered correctly.
- Request does not contain the selected index.
- A wrong-index decryption attempt using the selected secret does not recover the other item.

## Results
Run the notebook or Python file and paste the actual output here. Do not invent results.

## Limitations
The implementation uses 512-bit RSA for classroom speed and is not secure for real use. It is not malicious-secure. The wrong-index test is illustrative and is not a formal security proof. A production implementation should use a vetted OT protocol and modern cryptographic parameters.

## Conclusion
The prototype demonstrates the message flow of 1-out-of-N OT and the separation between the receiver's private choice and the sender-visible request. Security claims are limited to an educational semi-honest demonstration.
