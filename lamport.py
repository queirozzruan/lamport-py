class Processo:
    def __init__(self, id_nome):
        self.id = id_nome
        self.relogio = 0  # Inicializa em 0

    def __str__(self):
        return f"[{self.id} | Relógio: {self.relogio}]"

    def evento_interno(self):
        # Regra 1: Incrementa antes de executar
        self.relogio += 1
        print(f"{self.id}: Evento Interno -> Relógio atualizado para {self.relogio}")

    def enviar_mensagem(self, destinatario_id):
        # Regra 1: Incrementa antes de enviar
        self.relogio += 1
        timestamp_envio = self.relogio

        print(
            f"{self.id}: Enviando msg para {destinatario_id} com timestamp ({timestamp_envio}) -> Relógio atualizado para {self.relogio}"
        )

        # Retorna o timestamp para ser usado pelo receptor
        return timestamp_envio

    def receber_mensagem(self, remetente_id, timestamp_recebido):
        print(
            f"{self.id}: Recebendo msg de {remetente_id} com timestamp ({timestamp_recebido})"
        )

        # Regra 2 (Recebimento): Ajusta L_j = max(L_j, t)
        self.relogio = max(self.relogio, timestamp_recebido)

        # Regra 1 (aplicada após ajuste conforme instrução): Incrementa o relógio
        self.relogio += 1

        print(f"   ↳ {self.id}: Relógio ajustado e incrementado para {self.relogio}")


# --- Execução da Simulação ---

print("--- Início da Simulação de Lamport ---\n")

# Inicialização dos Processos
p1 = Processo("P1")
p2 = Processo("P2")
p3 = Processo("P3")

# Sequência de Eventos

# 1. P1: Evento interno.
p1.evento_interno()

# 2. P2: Envia mensagem para P3.
msg_p2_para_p3 = p2.enviar_mensagem("P3")

# 3. P3: Recebe mensagem de P2.
p3.receber_mensagem("P2", msg_p2_para_p3)

# 4. P1: Envia mensagem para P2.
msg_p1_para_p2 = p1.enviar_mensagem("P2")

# 5. P3: Evento interno.
p3.evento_interno()

# 6. P2: Recebe mensagem de P1.
p2.receber_mensagem("P1", msg_p1_para_p2)

# 7. P2: Envia mensagem para P1.
msg_p2_para_p1 = p2.enviar_mensagem("P1")

# 8. P1: Recebe mensagem de P2.
p1.receber_mensagem("P2", msg_p2_para_p1)

print("\n--- Estado Final dos Relógios ---")
print(p1)
print(p2)
print(p3)
