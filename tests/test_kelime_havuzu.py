import random
import re

from services import kelime_havuzu as h
from services.data_generator import CONCLUSIONS, EMPLOYERS, EXAM_FIELDS, FORM_SCHEMA, JOB_PROFILES, generate_records

ETIKET = {a: e for a, e, *_ in FORM_SCHEMA}


def _kayitlar(tohum=1, adet=400, **kw):
    random.seed(tohum)
    return generate_records(adet, **kw)


def test_cesit_artti():
    k = _kayitlar(fill_rate=85, repeat_rate=0)
    farkli = lambda a: len({x[ETIKET[a]] for x in k} - {""})
    assert farkli("calisan_meslegi") > 60
    assert farkli("isveren_unvani") > 150
    assert farkli("calisan_yaptigi_is") > 60
    assert farkli("calisan_ev_adresi") > 80


def test_meslek_isverenin_sektorune_uyar():
    sektor = {f"{o} {t}": s for s, turler in h._FIRMA_TUR.items() for t in turler for o in h._FIRMA_ON}
    market = {j["profession"] for j in JOB_PROFILES}
    eski = {e[0] for e in EMPLOYERS}
    for x in _kayitlar(2, repeat_rate=30, fill_rate=85):
        firma, meslek = x[ETIKET["isveren_unvani"]], x[ETIKET["calisan_meslegi"]]
        if firma in eski:
            assert meslek in market
        elif firma:
            s = next(v for ad, v in sektor.items() if firma.startswith(ad + " "))
            assert meslek in {m for m, *_ in h.ISLER[s]}


def test_ayni_kisi_ayni_isveren():
    kisi = {}
    for x in _kayitlar(3, repeat_rate=40, fill_rate=85):
        if x[ETIKET["isveren_unvani"]]:
            kisi.setdefault(x["Kişi No"], set()).add(x[ETIKET["isveren_unvani"]])
    assert all(len(v) == 1 for v in kisi.values())


def test_metinler_kutuya_sigar():
    for isler in h.ISLER.values():
        assert all(len(m) <= 24 and len(i) <= 18 and len(b) <= 16 for m, i, b in isler)
        assert len({b for _m, _i, b in isler}) > 1  # iş değişikliği başka bölüm bulabilmeli
    assert max(len(h.yeni_isveren(random)[0]) for _ in range(5000)) <= 42
    assert max(len(h.onceki_isyeri(random)) for _ in range(5000)) <= 24
    assert all(len(m) <= {"minimal": 11, "normal": 22, "detailed": 40, "abnormal": 25}[p] for v in EXAM_FIELDS.values() for p, l in v.items() for m in l)
    assert all(len(m) <= 32 for l in CONCLUSIONS.values() for m in l)


def test_listelerde_tekrar_ve_yabanci_karakter_yok():
    for v in EXAM_FIELDS.values():
        assert all(len(v[p]) == len(set(v[p])) for p in ("normal", "detailed", "abnormal"))
    assert all(len(l) == len(set(l)) for l in CONCLUSIONS.values())
    metin = " ".join([*h.DOGUM_YERLERI, *h._FIRMA_ON, *(x for l in h.ISLER.values() for t in l for x in t)])
    assert not re.search(r"[^A-Za-zÇĞİÖŞÜçğıöşüâ .\-]", metin)
