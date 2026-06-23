# Exercícios de Modelagem no Ciclo de Vida

## Estrutura

```
atv-eng-software/
└── atv1/
    ├── ex1.py   # Design vs Código — Biblioteca
    ├── ex2.py   # Entrega Incremental — Pedido de Vendas
    ├── ex3.py   # Validação com TDD — Classe Aluno
    └── ex4.py   # Simplicidade e XP — Classe Pedido
```

---

## Exercícios

### Ex 1 — Design vs Código (`ex1.py`)
Mapeamento de domínio de uma biblioteca com três entidades independentes.

**Classes:** `Livro`, `Usuario`, `Emprestimo`

**Saída esperada:**
```
Livro('Engenharia de Software', disponível)
Livro('Engenharia de Software', emprestado)
Usuario('Ana', 1 empréstimo(s))
Livro('Engenharia de Software', disponível)
Usuario('Ana', 0 empréstimo(s))
```

---

### Ex 2 — Entrega Incremental (`ex2.py`)
Domínio comercial de vendas fatiado em duas entidades autônomas.

**Classes:** `Produto`, `ItemPedido`

**Saída esperada:**
```
ItemPedido(produto='Notebook', qtd=2, subtotal=R$7000.00)
ItemPedido(produto='Mouse', qtd=3, subtotal=R$450.00)
Total do pedido: R$7450.00
```

---

### Ex 3 — Validação com TDD (`ex3.py`)
Classe de domínio com ciclo Red-Green-Refactor completo.

**Classes:** `Aluno`, `TestAluno`

**Saída esperada:**
```
Média: 7.83 — Aprovado

Rodando testes TDD...
test_media_com_notas ... ok
test_media_sem_notas_levanta_erro ... ok
test_nota_invalida ... ok
test_situacao_aprovado ... ok
test_situacao_recuperacao ... ok
test_situacao_reprovado ... ok
----------------------------------------------------------------------
Ran 6 tests in 0.019s
OK
```

---

### Ex 4 — Simplicidade e XP (`ex4.py`)
Refatoração de código procedural para orientação a objetos com controle de estado.

**Classes:** `Produto`, `ItemPedido`, `Pedido`

**Saída esperada:**
```
Pedido(nº1001, status='aguardando', total=R$2650.00)
Status: em_processamento
Status: enviado
Erro esperado: Status inválido: 'voando'. Valores aceitos: ('aguardando', 'em_processamento', 'enviado', 'cancelado')
```

---

## Como executar

```bash
python ex1.py
python ex2.py
python ex3.py
python ex4.py
```

> Requer Python 3.10+