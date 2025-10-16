"""
Executa todas as quatro questões da Atividade 2 (Estruturas de Dados)
Autor: Hugo Vieira
"""

# ---------------------- Q1 - contaPar (Pilha) ----------------------
print("=" * 60)
print("QUESTÃO 1 - Função recursiva contaPar (Pilha)")
print("-" * 60)

class Stack:
    def __init__(self):
        self._dados = []
    def push(self, x): self._dados.append(x)
    def pop(self):
        if self.is_empty():
            raise IndexError("Pilha vazia")
        return self._dados.pop()
    def is_empty(self): return len(self._dados) == 0
    def __repr__(self): return f"Stack({self._dados})"

def contaPar(pilha: Stack) -> int:
    if pilha.is_empty():
        return 0
    x = pilha.pop()
    qtd_restante = contaPar(pilha)
    pilha.push(x)
    return (1 if (isinstance(x, int) and x % 2 == 0) else 0) + qtd_restante

# Testes Q1
p1 = Stack()
p2 = Stack(); [p2.push(x) for x in [1, 3, 5, 7]]
p3 = Stack(); [p3.push(x) for x in [2, 4, 6, 8]]
p4 = Stack(); [p4.push(x) for x in [1, 2, 3, 4, 5, 6]]

print("Pilha vazia:", contaPar(p1))
print("Só ímpares:", contaPar(p2))
print("Só pares:", contaPar(p3))
print("Mista:", contaPar(p4))


# ---------------------- Q2 - Parênteses (Pilha) ----------------------
print("\n" + "=" * 60)
print("QUESTÃO 2 - Verificação de parênteses balanceados")
print("-" * 60)

class Stack2:
    def __init__(self): self._dados = []
    def push(self, x): self._dados.append(x)
    def pop(self): return self._dados.pop() if self._dados else None
    def is_empty(self): return len(self._dados) == 0

def parenteses_corretos(expr: str) -> bool:
    pilha = Stack2()
    for ch in expr:
        if ch == '(':
            pilha.push(ch)
        elif ch == ')':
            if pilha.is_empty():
                return False
            pilha.pop()
    return pilha.is_empty()

# Testes Q2
testes = ["(())", "(()())", "()()", "a+(b*(c+d))", ")(", "(()(", "))((", ")(a+b)"]
for t in testes:
    print(f"{t:15} -> {parenteses_corretos(t)}")


# ---------------------- Q3 - Inverter Fila ----------------------
print("\n" + "=" * 60)
print("QUESTÃO 3 - Inverter Fila usando apenas Fila e Pilha")
print("-" * 60)

class Stack3:
    def __init__(self): self._dados = []
    def push(self, x): self._dados.append(x)
    def pop(self): return self._dados.pop()
    def is_empty(self): return len(self._dados) == 0

class Queue:
    def __init__(self): self._dados = []
    def enqueue(self, x): self._dados.append(x)
    def dequeue(self): return self._dados.pop(0)
    def is_empty(self): return len(self._dados) == 0
    def __repr__(self): return f"Queue({self._dados})"

def inverter_fila(F: Queue):
    P = Stack3()
    while not F.is_empty():
        P.push(F.dequeue())
    while not P.is_empty():
        F.enqueue(P.pop())

# Teste Q3
F = Queue()
for v in [1, 2, 3, 4, 5]:
    F.enqueue(v)
print("Antes:", F)
inverter_fila(F)
print("Depois:", F)


# ---------------------- Q4 - Intercalar Filas ----------------------
print("\n" + "=" * 60)
print("QUESTÃO 4 - Intercalar duas Filas")
print("-" * 60)

class Queue2:
    def __init__(self): self._dados = []
    def enqueue(self, x): self._dados.append(x)
    def dequeue(self): return self._dados.pop(0)
    def is_empty(self): return len(self._dados) == 0
    def __repr__(self): return f"Queue({self._dados})"

def intercalar_filas(F1: Queue2, F2: Queue2) -> Queue2:
    R = Queue2()
    while not F1.is_empty() or not F2.is_empty():
        if not F1.is_empty():
            R.enqueue(F1.dequeue())
        if not F2.is_empty():
            R.enqueue(F2.dequeue())
    return R

# Teste Q4
F1 = Queue2(); [F1.enqueue(x) for x in [1, 2, 4]]
F2 = Queue2(); [F2.enqueue(x) for x in [3, 5, 9]]
print("F1:", F1)
print("F2:", F2)
print("Resultado:", intercalar_filas(F1, F2))

print("\n" + "=" * 60)
print("Execução finalizada com sucesso!")
print("=" * 60)
