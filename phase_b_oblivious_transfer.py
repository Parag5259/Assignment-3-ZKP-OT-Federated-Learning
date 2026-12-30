# Assignment 3 - Phase B: 1-out-of-N Oblivious Transfer
# Educational RSA-based prototype for semi-honest parties.
# NOT production-ready: 512-bit RSA is insecure; no malicious security.

import hashlib, json, secrets, time
from math import gcd

def is_probable_prime(n, rounds=16):
    if n < 2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n == p: return True
        if n % p == 0: return False
    d, s = n-1, 0
    while d % 2 == 0:
        d //= 2; s += 1
    for _ in range(rounds):
        a = secrets.randbelow(n-3)+2
        x = pow(a,d,n)
        if x in (1,n-1): continue
        for __ in range(s-1):
            x = pow(x,2,n)
            if x == n-1: break
        else: return False
    return True

def generate_prime(bits=256):
    while True:
        x = secrets.randbits(bits) | (1 << (bits-1)) | 1
        if is_probable_prime(x): return x

def generate_rsa_keypair(bits=512):
    e, half = 65537, bits//2
    while True:
        p, q = generate_prime(half), generate_prime(half)
        if p == q: continue
        phi = (p-1)*(q-1)
        if gcd(e,phi) == 1:
            n = p*q
            return (n,e), (n,pow(e,-1,phi))

def derive_key(secret_int, index, length):
    raw = secret_int.to_bytes(max(1,(secret_int.bit_length()+7)//8),"big")
    out, counter = bytearray(), 0
    while len(out) < length:
        out.extend(hashlib.sha256(
            b"EDU-OT-v1|" + raw + b"|" + str(index).encode() + b"|" +
            str(counter).encode()).digest())
        counter += 1
    return bytes(out[:length])

def xor_bytes(a,b):
    return bytes(x^y for x,y in zip(a,b))

def sender_setup(messages):
    if not messages: raise ValueError("At least one message is required.")
    pub, priv = generate_rsa_keypair()
    n,e = pub
    xs = [secrets.randbelow(n-1)+1 for _ in messages]
    return {"public_key":pub,"x_values":xs,"item_count":len(messages)}, {
        "private_key":priv,"messages":[bytes(m) for m in messages]}

def receiver_create_request(public_setup, choice_index):
    n,e = public_setup["public_key"]
    xs = public_setup["x_values"]
    if not 0 <= choice_index < len(xs): raise IndexError("Invalid choice index.")
    k = secrets.randbelow(n-2)+1
    v = (xs[choice_index] + pow(k,e,n)) % n
    return {"v":v}, {"k":k,"choice_index":choice_index}

def sender_create_responses(public_setup, sender_secret, request):
    n,e = public_setup["public_key"]
    _,d = sender_secret["private_key"]
    if sender_secret["private_key"][0] != n: raise ValueError("Key mismatch.")
    v = int(request["v"])
    ciphertexts = []
    for j,msg in enumerate(sender_secret["messages"]):
        candidate = (v-public_setup["x_values"][j]) % n
        root = pow(candidate,d,n)
        ciphertexts.append(xor_bytes(msg,derive_key(root,j,len(msg))))
    return {"ciphertexts":ciphertexts}

def receiver_decrypt_selected(receiver_secret, response):
    i,k = receiver_secret["choice_index"],receiver_secret["k"]
    ct = response["ciphertexts"][i]
    return xor_bytes(ct,derive_key(k,i,len(ct)))

def run_phase_b():
    print("="*64)
    print("ASSIGNMENT 3 - PHASE B: 1-OUT-OF-N OBLIVIOUS TRANSFER")
    print("="*64)
    messages = [b"Model update option A", b"Aggregation mask option B",
                b"Stratum class option C", b"Model slice option D",
                b"Private parameter option E"]
    choice = 2
    print("\\n[1] Sender has",len(messages),"items.")
    t0=time.perf_counter()
    public_setup,sender_secret=sender_setup(messages)
    setup_ms=(time.perf_counter()-t0)*1000
    print("[2] RSA toy keypair and random offsets generated.")
    request,receiver_secret=receiver_create_request(public_setup,choice)
    print("[3] Receiver selected index:",choice)
    print("[4] Request fields:",list(request.keys()))
    print("    Choice index sent explicitly:", "choice_index" in request)
    t0=time.perf_counter()
    response=sender_create_responses(public_setup,sender_secret,request)
    response_ms=(time.perf_counter()-t0)*1000
    recovered=receiver_decrypt_selected(receiver_secret,response)
    selected_ok=(recovered==messages[choice])
    print("\\n[5] Selected message:",recovered.decode())
    print("    Selected message recovered:",selected_ok)
    other=(choice+1)%len(messages)
    wrong_mask=derive_key(receiver_secret["k"],other,len(response["ciphertexts"][other]))
    wrong_attempt=xor_bytes(response["ciphertexts"][other],wrong_mask)
    wrong_not_recovered=(wrong_attempt != messages[other])
    print("\\n[6] Wrong-index attempt does not recover other item:",wrong_not_recovered)
    sender_view_hides_choice=("choice_index" not in request and "k" not in request)
    print("\\n[7] Sender request contains choice index:", "choice_index" in request)
    print("    Sender request contains receiver secret:", "k" in request)
    results={
        "number_of_items":len(messages),
        "selected_index_zero_based":choice,
        "selected_message_recovered":bool(selected_ok),
        "request_omits_choice_index":bool(sender_view_hides_choice),
        "wrong_index_attempt_does_not_recover_other_item":bool(wrong_not_recovered),
        "key_setup_time_ms":round(setup_ms,4),
        "sender_response_time_ms":round(response_ms,4),
        "security_model":"semi-honest educational prototype",
        "security_note":"512-bit toy RSA; not production secure; no malicious-party security."
    }
    passed=selected_ok and sender_view_hides_choice and wrong_not_recovered
    print("\\n[8] FINAL RESULTS")
    print(json.dumps(results,indent=2))
    print("\\nALL TESTS PASSED:",passed)
    print("PHASE B EXECUTION COMPLETED")
    return results

if __name__=="__main__":
    run_phase_b()
