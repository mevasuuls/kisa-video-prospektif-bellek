import pandas as pd
import pytest

from analysis.pm_on_analiz import (
    load_data,
    prepare_pm_data,
    pair_pre_post
)


def test_csv_dosyasi_yukleme(tmp_path):
    dosya = tmp_path / "ornek.csv"

    veri = pd.DataFrame({
        "folder_id": [1],
        "task": ["PM"],
        "interrupt": ["rest"],
        "measure": ["pre"],
        "accuracy": [0.80]
    })

    veri.to_csv(dosya, index=False)

    sonuc = load_data(dosya)

    assert len(sonuc) == 1
    assert "accuracy" in sonuc.columns


def test_olmayan_csv_dosyasi():
    with pytest.raises(FileNotFoundError):
        load_data("olmayan_dosya.csv")

def test_eksik_sutun_kontrolu(tmp_path):
    dosya = tmp_path / "eksik.csv"

    veri = pd.DataFrame({
        "folder_id": [1],
        "task": ["PM"],
        "interrupt": ["rest"]
    })

    veri.to_csv(dosya, index=False)

    with pytest.raises(ValueError):
        load_data(dosya)

def test_pm_verilerini_filtreleme():
    veri = pd.DataFrame({
        "folder_id": [1, 1, 2],
        "task": ["PM", "LD", "PM"],
        "interrupt": ["rest", "rest", "tiktok"],
        "measure": ["pre", "pre", "post"],
        "accuracy": [0.80, 0.90, 0.60]
    })

    sonuc = prepare_pm_data(veri)

    assert len(sonuc) == 2
    assert all(sonuc["task"].str.upper() == "PM")


def test_pre_post_verilerini_eslestirme():
    veri = pd.DataFrame({
        "folder_id": [1, 1, 2, 2],
        "task": ["PM", "PM", "PM", "PM"],
        "interrupt": ["rest", "rest", "tiktok", "tiktok"],
        "measure": ["pre", "post", "pre", "post"],
        "accuracy": [0.80, 0.90, 0.70, 0.50]
    })

    pm = prepare_pm_data(veri)
    sonuc = pair_pre_post(pm)

    assert len(sonuc) == 2
    assert "pre" in sonuc.columns
    assert "post" in sonuc.columns

def test_performans_degisimini_hesaplama():
    veri = pd.DataFrame({
        "folder_id": [1, 1],
        "task": ["PM", "PM"],
        "interrupt": ["rest", "rest"],
        "measure": ["pre", "post"],
        "accuracy": [0.80, 0.90]
    })

    pm = prepare_pm_data(veri)
    sonuc = pair_pre_post(pm)

    assert sonuc.iloc[0]["change"] == pytest.approx(0.10)
