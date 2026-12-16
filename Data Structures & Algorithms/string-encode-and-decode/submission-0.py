class Solution:

    def encode(self, strs: List[str]) -> str:
        partes=[]
        for s in strs:
            partes.append(str(len(s))+"#"+s)
        return "".join(partes)

    def decode(self, s: str) -> List[str]:
        resultado = []
        i=0

        while i<len(s):
            j=i
            while s[j] !="#":
                j += 1
            largo = int(s[i:j])
            inicio=j+1
            resultado.append(s[inicio:inicio+largo])
            i = inicio + largo
        return resultado
