# OVERCLOCKED DRIVER database

Version 2 includes AMD GPIO v2 metadata. All four model IDs come from the NTamd64 section of the verified INF. No driver binaries are hosted here.

Each database category is a JSON array conforming to database.schema.json. Use only vetted manufacturer HTTPS sources for ZIP packages or direct Microsoft Update Catalog links for flat CABs up to 64 MiB or authorized GitHub Release assets. Record the original URL, redistribution rights and attribution in Source. List every relative file path with forward slashes, one INF, its Microsoft-signed catalog and all required files. Publisher must be the verified catalog signer. Models must be literal IDs from the applicable NTamd64 manufacturer model sections. Windows values are "10" and "11". Date uses YYYY-MM-DD. Size is in bytes. Review every INF, package license and hash before signing.

On the trusted Windows signing account run pwsh ./Sign.ps1 -Version N with a strictly increasing number. The CNG key stays outside Git. Clients pin the public key independently. Index signatures use ECDSA P-256 SHA-256 in IEEE P1363 format over exact bytes. Run python validate.py with cryptography and jsonschema installed. Commit all signed changes together. Actions validates and publishes metadata on main. Never put private keys or unlicensed packages here.

