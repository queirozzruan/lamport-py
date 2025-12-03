# Simulação de Relógios Lógicos de Lamport

Uma implementação simples em **Python** do algoritmo de Relógios Lógicos de Lamport, utilizada para ordenar eventos em sistemas distribuídos.

## 📋 Sobre o Projeto
Este script simula 3 processos (P1, P2, P3) trocando mensagens e executando eventos internos. O objetivo é demonstrar como os relógios lógicos são atualizados para manter a consistência causal.

### Regras Implementadas:
1.  **Evento Interno/Envio:** O relógio é incrementado (`L = L + 1`).
2.  **Recebimento:** O relógio é ajustado para o maior valor entre o local e o recebido, e depois incrementado (`L = max(L, timestamp_msg) + 1`).

## 🚀 Como Executar

Certifique-se de ter o **Python 3** instalado.

1. Salve o código como `relogios_lamport.py`.
2. Execute no terminal:

```bash
python relogios_lamport.py
