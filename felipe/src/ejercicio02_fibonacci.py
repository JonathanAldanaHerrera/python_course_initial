# fibonacci: Es la secuencia donde cada número es la suma de los dos anteriores
def gen_fibonacci_topado(limit: int):
    '''Generacion Fibonacci hasta tope'''
    print("Gen Init")
    a, b = 0,1 # multi ejercio 1
    while a <= limit: # sustituye for
        yield a  # estado del valores inicial 'a'
        a,b =b, a+b # seq fibonacci a
    print("Gen End")

for numero_seq in gen_fibonacci_topado(12):
    print("seq Fibb ", numero_seq)