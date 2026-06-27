import datetime
from cryptography import x509
from cryptography.x509.oid import NameOID
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa

import os
import sys
from pathlib import Path


def getcdir(app_name: str) -> str:
    def sanitize_name(name: str) -> str:
        invalid_chars = '<>:"/\\|?*'
        for char in invalid_chars:
            name = name.replace(char, '_')
        name = name.rstrip('.')
        return name.strip() or "MyApp"

    app_name = sanitize_name(app_name)
    home = Path.home()

    if sys.platform == "win32":
        appdata = Path(os.environ.get('APPDATA', home))
        base = appdata / app_name

    elif sys.platform == "darwin":
        base = home / "Library" / "Application Support" / app_name

    else:
        xdg_config = os.environ.get('XDG_CONFIG_HOME')
        if xdg_config:
            base = Path(xdg_config) / app_name
        else:
            base = home / ".config" / app_name

    cdir = base / "ssl"
    cdir.mkdir(parents=True, exist_ok=True)
    return str(cdir.resolve())

#internal loW leVel File Create Certificate
def wvfcreatcert(sitename, fname):
    pvk = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048
    )

    subject = issuer = x509.Name([
        x509.NameAttribute(NameOID.COUNTRY_NAME, "RU"),
        x509.NameAttribute(NameOID.STATE_OR_PROVINCE_NAME, "Moscow"),
        x509.NameAttribute(NameOID.LOCALITY_NAME, "Moscow"),
        x509.NameAttribute(NameOID.ORGANIZATION_NAME, "Spartan Certification Center (SCC)"),
        x509.NameAttribute(NameOID.COMMON_NAME, sitename),
    ])

    cert = (
        x509.CertificateBuilder()
        .subject_name(subject)
        .issuer_name(issuer)
        .public_key(pvk.public_key())
        .serial_number(x509.random_serial_number())
        .not_valid_before(datetime.datetime.now(datetime.timezone.utc))
        .not_valid_after(datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(days=365))
        .add_extension(
            x509.SubjectAlternativeName([x509.DNSName(sitename)]),
            critical=False,
        )
        .sign(pvk, hashes.SHA256())
    )

    d = getcdir("spartan-"+sitename)
    pubname = d+"/"+fname+"-pub.pem"
    certname = d+"/"+fname+".pem"

    with open(pubname, "wb") as f:
        f.write(pvk.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.TraditionalOpenSSL,
            encryption_algorithm=serialization.NoEncryption()
        ))

    with open(certname, "wb") as f:
        f.write(cert.public_bytes(serialization.Encoding.PEM))

    return pubname, certname