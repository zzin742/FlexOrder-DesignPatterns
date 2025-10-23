# 💼 FlexOrder-DesignPatterns
### Projeto de Refatoração de Sistema Legado com Padrões de Projeto

**Aluno:** José Henrique Teixeira Luiz  
**RA:** 3225002  
**Faculdade:** Centro Universitário UNIFAAT  
**Disciplina:** Engenharia de Software  
**Professor:** Ale Tavares  

---

## 🎯 Objetivo
Refatorar um sistema de checkout monolítico aplicando **Padrões de Projeto Estruturais e Comportamentais** para melhorar o acoplamento, a coesão e o atendimento aos princípios **SOLID** — em especial o **SRP (Single Responsibility Principle)** e o **OCP (Open/Closed Principle)**.

---

## 🧠 Padrões Aplicados

### 1. Strategy (Comportamental)
**Problema Resolvido:**  
O código antigo possuía métodos fixos de pagamento e frete, exigindo modificações a cada nova regra.

**Solução:**  
Criamos interfaces (`EstrategiaPagamento`, `EstrategiaFrete`) e implementações concretas (`PagamentoPix`, `PagamentoCredito`, `FreteNormal`, `FreteExpresso`).  
Agora, novos métodos de pagamento ou frete podem ser adicionados **sem alterar o código existente**, apenas criando novas classes.

---

### 2. Decorator (Estrutural)
**Problema Resolvido:**  
A lógica de descontos e taxas estava embutida dentro da classe principal, ferindo o OCP e aumentando o acoplamento.

**Solução:**  
Implementamos uma hierarquia de decorators (`DescontoPix`, `TaxaEmbalagemPresente`) sobre a interface `CustoBase`.  
Dessa forma, descontos e taxas podem ser aplicados **dinamicamente**, sem alterar o código base do pedido.

---

### 3. Facade (Estrutural)
**Problema Resolvido:**  
O método `finalizar_compra()` no código legado era muito complexo e misturava várias responsabilidades (pagamento, estoque, nota fiscal, etc).

**Solução:**  
Criamos a classe `CheckoutFacade`, que oferece uma interface única e simples (`concluir_transacao`) para o cliente.  
Ela orquestra o funcionamento dos subsistemas (`SistemaEstoque`, `GeradorNotaFiscal`) e das estratégias, simplificando o uso e reduzindo o acoplamento.

---

## 🏗️ Estrutura do Projeto
```
FlexOrder-DesignPatterns/
│
├── src/
│   ├── estrategias/        # Padrão Strategy
│   ├── decorators/         # Padrão Decorator
│   ├── facade/             # Padrão Facade
│   ├── pedido.py           # Classe central de pedido
│   └── main.py             # Execução principal do sistema
│
└── README.md
```

---

## 🚀 Como Executar
1. Certifique-se de ter o **Python 3.10+** instalado.  
2. No terminal, navegue até a pasta `src/` do projeto.  
3. Execute:
   ```bash
   python3 main.py
   ```
4. Observe no console o processo completo de checkout:
   - Verificação e reserva de produto  
   - Cálculo de frete  
   - Pagamento  
   - Geração de nota fiscal  

---

## 📚 Resultados
O código agora:
- Está **modularizado** e **de fácil manutenção**;  
- Segue os princípios **SRP** e **OCP**;  
- Permite expansão de novas regras sem alterar classes existentes;  
- Demonstra claramente os padrões **Strategy**, **Decorator** e **Facade** trabalhando em conjunto.

---

## 🧩 Base de Referência
Este projeto foi desenvolvido com base nos conceitos e desafios propostos no repositório do professor  
**“Engenharia de Software Orientada a Padrões: Exemplos em Python” (Ale Tavares).**

---

✳️ **Trabalho desenvolvido para a disciplina de Engenharia de Software - UNIFAAT (2025)**
