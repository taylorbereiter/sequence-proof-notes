"""Combine the 339 transfer certificates with the latest four-valent restrictions."""
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import argparse
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("archives",type=Path)
    p.add_argument("--workers",type=int,default=3)
    p.add_argument("--output",type=Path)
    args=p.parse_args()
    assert __debug__ and args.workers>=1
    def packet(name,digest):
        src=args.archives/f"gomboc-{name}.zip"
        assert sha256(src.read_bytes()).hexdigest()==digest,name
        return ZipFile(src)
    with packet("ninth-tree-census","859bbe08555e62949da3c039f52e895324e4909d429d5660264ce5c1cc0004a5") as z:
        baseline=json.loads(z.read("peak-return-546-opposite.json"))["layouts"]
    current=defaultdict(set)
    with packet("layout-339-transfer-round","d161b87928f61d202e051e3bbf5a375fd6eb881ab35fb9c139d5f7906e84fe62") as z:
        assert not json.loads(z.read("remaining.json"))
        sources=json.loads(z.read("portable.json"))
        for routes in sources.values():
            for m,t,r,binding in routes:
                current[m].add((t,r))
    with TemporaryDirectory() as temp:
        root=Path(temp)
        with packet("peak-return-atlas","23bc35ac112a869cfb8971178fb7f32805cbc0d30c44d3b008354ed8db044ba2") as z:
            z.extractall(root)
        with ZipFile(root/"gomboc-seventeen-edge-workload-census.zip") as z:
            z.extractall(root/"input")
        with ZipFile(root/"gomboc-four-valent-peak-trees.zip") as z:
            allowed={json.loads(z.read(n))["shape"] for n in z.namelist() if n.startswith("certificates/") and n.endswith(".json")}
        assert len(allowed)==9
        sites=root/"input"
        sys.path[:0]=[str(root),str(sites),str(sites/"jointcut-519-release")]
        from jointcut_workload_census import NODE, Layout
        from peak_return_atlas import classify
        atlas=json.loads((sites/"jointcut-519-release"/"atlas.json").read_bytes())
        old=defaultdict(set)
        for family in ("axial","fourfold"):
            with (sites/f"e17dual_{family}_whole_release"/"manifest.json").open() as f:
                for v in json.load(f).values():
                    if v["kind"]=="shared":
                        for m,t,r,_ in v["direct"]+v["external"]:
                            old[m].add((t,r))
        live=sorted(int(k) for k in baseline if k!="339")
        assert len(live)==545
        def scan(group):
            measured={}
            cmd=["node","-e",NODE,"--",json.dumps(group),"--transfer=child-final-catalog.json"]
            with subprocess.Popen(cmd,cwd=sites,stdout=subprocess.PIPE,text=True) as child:
                for line in child.stdout:
                    m,rows=json.loads(line)
                    layout=Layout(atlas[m])
                    totals,_=classify(layout,rows,old[m]|current[m],{"all":allowed,"endpoint":set()})
                    assert 0<=totals[-1]<=baseline[str(m)][-1]
                    measured[m]=totals
                    layout.images.cache_clear()
                assert child.wait()==0
            return measured
        with ThreadPoolExecutor(args.workers) as pool:
            results=pool.map(scan,[live[i::args.workers] for i in range(args.workers)])
            rows=dict(sorted((m,v) for subset in results for m,v in subset.items()))
        # The second implementation reads its two manifests directly. Add the authentic
        # new bindings to the temporary copy and use its separate symmetry and rim tests.
        manifest=sites/"e17dual_axial_whole_release"/"manifest.json"
        profiles=json.loads(manifest.read_bytes())
        for name,routes in sources.items():
            key="verified-339-"+name
            assert key not in profiles
            profiles[key]={"kind":"shared","direct":routes,"external":[]}
        manifest.write_text(json.dumps(profiles))
        words=root/"nine-words.json"
        words.write_text(json.dumps({"all":sorted(allowed),"endpoint":[]}))
        comparison=root/"compare.json"
        comparison.write_text(json.dumps({"layouts":rows}))
        subprocess.run(["node",str(root/"peak_return_audit.cjs"),str(words),str(comparison),
                        "--transfer=child-final-catalog.json"],cwd=sites,check=True)
    measured={m:v[-1] for m,v in rows.items()}
    assert sorted(measured)==live
    diffs=[baseline[str(m)][-1]-n for m,n in measured.items()]
    assert len(measured)==545 and min(measured.values())>0
    assert (sum(measured.values()),sum(diffs),sum(x>0 for x in diffs))==(686763,18566,276)
    print("Remaining layouts",sum(v>0 for v in measured.values()),"remaining assignments",sum(measured.values()),
          "portable exclusions beyond layout 339",sum(diffs),"other layouts affected",sum(x>0 for x in diffs))
    if args.output:
        args.output.write_text(json.dumps(measured,separators=(",",":"))+"\n")

if __name__=="__main__":
    main()
