"""Merge Gigahorse raw output into gigahorse.tac with the ORIGINAL batch6 merge.py header builder (imported
read-only), so the TAC format is byte-identical to the corpus. Usage: merge_pilot.py <raw_root> <dataset_root> ids..."""
import importlib.util, sys, os
spec = importlib.util.spec_from_file_location('m', '/home/btechproject/thikm_workspace/giga_batch6/_scripts/merge.py')
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
raw_root, ds = sys.argv[1], sys.argv[2]
for gid in sys.argv[3:]:
    raw = f'{raw_root}/{gid}'; tac = f'{raw}/contract.tac'
    if not (os.path.exists(tac) and os.path.getsize(tac) > 0 and os.path.exists(f'{raw}/PublicFunction.csv')):
        print(gid, 'FAILED'); continue
    header, proxy, nfunc = m.build_header(gid, raw)
    out = header + '// ---- Gigahorse TAC ----\n' + open(tac, 'rb').read().decode('utf-8', errors='replace')
    os.makedirs(f'{ds}/{gid}', exist_ok=True)
    open(f'{ds}/{gid}/gigahorse.tac', 'w').write(out)
    print(gid, 'OK', 'proxy' if proxy else '', 'public_functions', nfunc)
