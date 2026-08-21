class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        d={}
        e=['b','a','l','o','n']
        for to in text:
            if to not in d:
                if to in e:
                    d[to]=1
            else:
                if to in e:
                    d[to]+=1
        if 'l' in d:
            d['l']//=2
        else:
            d['l']=0
        if 'o' in d:
            d['o']//=2
        else:
            d['o']=0
        for i in e:
            if i not in d:
                return 0
        minfr=None
        for k,v in d.items():
            if minfr is None or v<minfr:
                minfr=v
        return minfr

--------------------------------------------------------------------------------------
# solution 2 

class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        d={}
        e=['b','a','l','o','n']
        for to in text:
            if to not in d:
                if to in e:
                    d[to]=1
            else:
                if to in e:
                    d[to]+=1
        for i in e:
            if i not in d:
                d[i]=0           
        return min(d['b'],d['a'],d['n'],d['l']//2,d['o']//2)



        
            
        
