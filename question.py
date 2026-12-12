dlo=["jiri","charikot","mainapokahari","khawa"]
nep=["kathmandu","charikot","pokhara","makwanpur","narayani","jiri"]

nlist=[]
for item in dlo:
    if item in nep:
        nlist.append(item)

print(nlist)
