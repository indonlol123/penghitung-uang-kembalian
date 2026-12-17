"""CLI Python penghitung uang kembalian kasir beserta rincian pecahan rupiah."""
import argparse
PECAHAN=[100000,50000,20000,10000,5000,2000,1000,500,200,100]
def kembalian(bayar,total):
    kembali=int(bayar-total)
    if kembali<0: raise ValueError("uang bayar kurang")
    rincian={}
    for p in PECAHAN:
        if kembali>=p: rincian[p]=kembali//p; kembali%=p
    return int(bayar-total),rincian
def main():
    p=argparse.ArgumentParser(description="Hitung kembalian"); p.add_argument("bayar",type=float); p.add_argument("total",type=float); a=p.parse_args()
    k,r=kembalian(a.bayar,a.total); print(f"Kembalian: Rp{k:,}")
    for pecah,jml in r.items(): print(f"  {jml} x Rp{pecah:,}")
if __name__=="__main__": main()
