"""
Módulo de gerenciamento de pedidos refatorado para melhor legibilidade e manutenção.
"""

class GerenciadorPedidos:
    """Classe responsável pelo cálculo de subtotais, descontos e fretes de pedidos."""

    
    DESC_VIP = 0.85
    DESC_PREMIUM = 0.90
    DESC_CUPOM_10 = 0.90
    DESC_CUPOM_20 = 0.80
    LIMITE_FRETE_GRATIS = 200
    JUROS_CARTAO = 1.05

    def calcular_subtotal_itens(self, itens):
        """Calcula o subtotal bruto somando preços e quantidades (Remove Duplicação)."""
        return sum(item['preco'] * item['quantidade'] for item in itens)

    def _aplicar_descontos(self, total, cliente_tipo, cupom):
        """Calcula descontos baseados no tipo de cliente e cupom."""
        if cliente_tipo == 'vip':
            total *= self.DESC_VIP
        elif cliente_tipo == 'premium':
            total *= self.DESC_PREMIUM

        if cupom == 'DESC10':
            total *= self.DESC_CUPOM_10
        elif cupom == 'DESC20':
            total *= self.DESC_CUPOM_20
        return total

    def _calcular_frete(self, regiao, total):
        """Define o valor do frete baseado na região e valor total."""
        if total > self.LIMITE_FRETE_GRATIS:
            return 0
        
        tabela_frete = {'SP': 15, 'RJ': 20, 'MG': 18}
        return tabela_frete.get(regiao, 30)

    def processar_pedido(self, cliente_nome, cliente_email, cliente_tipo,
                         itens, cupom, regiao, forma_pagamento):
        """Processa o pedido completo através de métodos extraídos."""
        subtotal = self.calcular_subtotal_itens(itens)
        total_com_desconto = self._aplicar_descontos(subtotal, cliente_tipo, cupom)
        
        frete = self._calcular_frete(regiao, total_com_desconto)
        total_final = total_com_desconto + frete

        if forma_pagamento == 'cartao':
            total_final *= self.JUROS_CARTAO

        total_final = round(total_final, 2)
        comprovante = (f"Pedido para {cliente_nome} ({cliente_email})\n"
                       f"Total: R$ {total_final}")

        return {
            'cliente': cliente_nome,
            'subtotal': total_com_desconto,
            'frete': frete,
            'total': total_final,
            'comprovante': comprovante
        }

    def calcular_total_relatorio(self, pedidos):
        """Calcula o total de vários pedidos reusando a lógica de subtotal."""
        return sum(self.calcular_subtotal_itens(p['itens']) for p in pedidos)