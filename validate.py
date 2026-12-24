import base64, json, hashlib, pathlib, jsonschema
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric import ec, utils
read=lambda path:pathlib.Path(path).read_bytes()
data=read('database/index.json')
sig=base64.b64decode(read('database/index.sig'))
assert len(sig)==64
key=serialization.load_der_public_key(base64.b64decode(read('public.key')))
key.verify(utils.encode_dss_signature(int.from_bytes(sig[:32],'big'),int.from_bytes(sig[32:],'big')),data,ec.ECDSA(hashes.SHA256()))
index=json.loads(data)
assert index['Schema']==1 and index['Version']>0
assert set(index['Categories'])==set(json.loads(read('metadata/categories.json')))
assert index['Categories']==json.loads(read('checksums/SHA256SUMS.json'))
ids=set()
for name,digest in index['Categories'].items():
    assert name.isalpha()
    buf=read('database/'+name+'.json')
    assert hashlib.sha256(buf).hexdigest().upper()==digest
    rows=json.loads(buf)
    jsonschema.validate(rows,json.loads(read('database.schema.json')))
    for row in rows:
        assert row['Id'] not in ids and row['Url'].startswith('https://') and row['OriginalUrl'].startswith('https://')
        assert row['MinBuild']<=row['MaxBuild'] and row['Inf'] in row['Files'] and row['Catalog'] in row['Files']
        ids.add(row['Id'])
print('Verified version',index['Version'],'packages',len(ids))
