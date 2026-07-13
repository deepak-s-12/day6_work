a=input("enter a sentence").strip()
a=a+" "
roc=-99999
ko=""
koo=""
k=0
for i in range(len(a)):
    if a[i]==" ":
        lene=i-k
        print(roc,lene,roc<lene,roc == lene,koo)
        if roc<lene or roc == lene:
            roc=lene
            koo=ko
            ko=""
        k=i+1
        ko=""
    else:
        ko+=a[i]
print(koo,roc)