import hashlib, json, time
import numpy as np
import matplotlib.pyplot as plt

SEED=2026
rng=np.random.default_rng(SEED)

# Reproducible synthetic binary-classification data
n,d=2400,12
X=rng.normal(size=(n,d))
w=np.array([1.2,-.9,.7,.5,-.4,.8,-.6,.3,.2,-.2,.4,-.5])
y=((X@w+.25*rng.normal(size=n))>0).astype(float)
X=(X-X.mean(0))/(X.std(0)+1e-8)
cut=int(.8*n); Xt,Xv=X[:cut],X[cut:]; yt,yv=y[:cut],y[cut:]

# Five label-skewed client partitions
order=np.argsort(yt)
clients=[(Xt[ix],yt[ix]) for ix in np.array_split(order,5)]

def sig(z): return 1/(1+np.exp(-np.clip(z,-30,30)))
def pred(p,x): return sig(x@p[:-1]+p[-1])
def local(p,x,y,epochs=3,lr=.12):
    q=p.copy()
    for _ in range(epochs):
        e=pred(q,x)-y
        q[:-1]-=lr*(x.T@e/len(y)); q[-1]-=lr*e.mean()
    return q
def score(p):
    pr=(pred(p,Xv)>=.5).astype(int)
    tp=((pr==1)&(yv==1)).sum(); tn=((pr==0)&(yv==0)).sum()
    fp=((pr==1)&(yv==0)).sum(); fn=((pr==0)&(yv==1)).sum()
    precision=tp/max(1,tp+fp); recall=tp/max(1,tp+fn)
    return dict(accuracy=float((tp+tn)/len(yv)),precision=float(precision),
                recall=float(recall),f1=float(2*precision*recall/max(1e-12,precision+recall)))
def avg(updates,sizes):
    a=np.asarray(sizes,dtype=float); a/=a.sum()
    return sum(v*u for v,u in zip(a,updates))

# Educational toy Schnorr-style opening proof (insecure tiny group).
P,Q,G=23,11,2
H=pow(G,3,P)
def hs(b): return int.from_bytes(hashlib.sha256(b).digest(),"big")%Q
def proof_gate(update,rr):
    m=hs(np.asarray(update,dtype="<f8").tobytes())
    r=int(rr.integers(1,Q)); C=pow(G,m,P)*pow(H,r,P)%P
    k=int(rr.integers(1,Q)); A=pow(H,k,P)
    c=hs(f"{C}:{m}:{A}".encode()); z=(k+c*r)%Q
    cc=hs(f"{C}:{m}:{A}".encode())
    ok=(pow(H,z,P)==(A*pow(C*pow(pow(G,m,P),-1,P)%P,cc,P))%P)
    norm=float(np.linalg.norm(update))
    return bool(ok and norm<=2.0)

# OT is only an audit-selection interface simulation, not cryptographic OT.
def ot_audit(items,chosen):
    request={"opaque_token":hashlib.sha256(f"demo:{chosen}".encode()).hexdigest()[:16]}
    return items[chosen],request

def run(mode,rounds=15):
    rr=np.random.default_rng(SEED); p=np.zeros(d+1); hist=[]; rejects=0; times=[]
    audit=None
    for rnd in range(rounds):
        ups=[]; sizes=[]; summaries=[]
        for cid,(xc,yc) in enumerate(clients):
            candidate=local(p,xc,yc); u=candidate-p
            summaries.append({"client":cid,"update_norm":float(np.linalg.norm(u))})
            if mode!="FedAvg":
                t=time.perf_counter(); accepted=proof_gate(u,rr)
                times.append((time.perf_counter()-t)*1000)
                if not accepted: rejects+=1; continue
            ups.append(u); sizes.append(len(yc))
        if mode=="FedAvg + ZKP + OT" and rnd==0:
            item,req=ot_audit(summaries,2)
            audit={"selected_audit_summary":item,"request_has_explicit_index":"choice_index" in req}
        if ups: p+=avg(ups,sizes)
        hist.append(score(p))
    return {"mode":mode,"history":hist,"final_metrics":hist[-1],
            "rejected_updates":rejects,"mean_gate_time_ms":float(np.mean(times)) if times else 0.0,
            "ot_audit":audit}

print("ASSIGNMENT 3 - PHASE C: FEDERATED LEARNING")
print("Synthetic dataset | 5 non-IID clients | 15 rounds")
results=[run(m) for m in ["FedAvg","FedAvg + ZKP","FedAvg + ZKP + OT"]]
print("\\nFINAL TEST METRICS")
print(f"{'Method':<22}{'Accuracy':>10}{'Precision':>11}{'Recall':>10}{'F1':>10}")
for r in results:
    m=r["final_metrics"]
    print(f"{r['mode']:<22}{m['accuracy']:>10.4f}{m['precision']:>11.4f}{m['recall']:>10.4f}{m['f1']:>10.4f}")
print("\\nOVERHEAD")
for r in results: print(r["mode"],"rejected=",r["rejected_updates"],"mean gate ms=",round(r["mean_gate_time_ms"],4))
print("OT audit demo:",results[-1]["ot_audit"])

plt.figure(figsize=(8,5))
for r in results: plt.plot([m["accuracy"] for m in r["history"]],marker="o",label=r["mode"])
plt.xlabel("Federated round"); plt.ylabel("Test accuracy"); plt.title("Accuracy across rounds")
plt.grid(alpha=.3); plt.legend(); plt.tight_layout(); plt.savefig("phase_c_accuracy.png",dpi=150); plt.show()

names=["accuracy","precision","recall","f1"]; x=np.arange(4); width=.25
plt.figure(figsize=(9,5))
for i,r in enumerate(results): plt.bar(x+(i-1)*width,[r["final_metrics"][k] for k in names],width,label=r["mode"])
plt.xticks(x,names); plt.ylim(0,1.05); plt.ylabel("Score"); plt.title("Final metric comparison")
plt.legend(); plt.grid(axis="y",alpha=.3); plt.tight_layout(); plt.savefig("phase_c_metrics_comparison.png",dpi=150); plt.show()

plt.figure(figsize=(8,4))
plt.bar([r["mode"] for r in results],[r["mean_gate_time_ms"] for r in results])
plt.ylabel("Mean gate time (ms)"); plt.title("Mean ZKP-gate processing time")
plt.xticks(rotation=12,ha="right"); plt.tight_layout(); plt.savefig("phase_c_gate_overhead.png",dpi=150); plt.show()

summary={"dataset":"synthetic binary classification","seed":SEED,"clients":len(clients),"rounds":15,
 "results":[{k:r[k] for k in ("mode","final_metrics","rejected_updates","mean_gate_time_ms","ot_audit")} for r in results],
 "limitations":["Synthetic data; not a benchmark.","Centralized simulation, not deployed multi-device FL.",
 "Toy insecure Schnorr-style gate; norm checked openly, not a ZK range proof.",
 "OT is a conceptual audit-selection simulation, not secure OT and not used to aggregate all clients."]}
with open("phase_c_results.json","w") as f: json.dump(summary,f,indent=2)
print("\\nSaved three PNG graphs and phase_c_results.json")
print("PHASE C EXECUTION COMPLETED")
