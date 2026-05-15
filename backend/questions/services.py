from .models import Question

class HintService:
    \"\"\"Classe que gerencia dicas e cálculo de XP com penalidade\"\"\"
    
    def __init__(self, question: Question, hints_used: int = 0):
        self.question = question
        self.hints_used = hints_used
    
    def get_hint(self, level: int) -> str:
        \"\"\"Retorna a dica conforme o nível solicitado\"\"\"
        # Variável para armazenar o texto da dica
        hint_text = ""
        
        # Estrutura condicional para escolher a dica certa
        if level == 1:
            hint_text = self.question.hint_level_1
        elif level == 2:
            hint_text = self.question.hint_level_2
        elif level == 3:
            hint_text = self.question.hint_level_3
        else:
            hint_text = "Nenhuma dica disponível neste nível."
        
        # Incrementa o contador de dicas usadas
        self.hints_used += 1
        
        return hint_text if hint_text else "Continue tentando! Revise sua lógica."
    
    def calculate_final_xp(self) -> int:
        \"\"\"Função que calcula XP final baseado nas dicas usadas\"\"\"
        # Variável local para armazenar XP base
        base_xp = self.question.base_xp
        
        # Aplica penalidade: 20% por dica (máximo 60%)
        penalty_percent = min(self.hints_used * self.question.penalty_per_hint, 60)
        
        # Calcula XP final
        final_xp = int(base_xp * (100 - penalty_percent) / 100)
        
        # Garante XP mínimo de 10 (não pode zerar)
        if final_xp < 10:
            final_xp = 10
        
        return final_xp
    
    def get_remaining_hints(self) -> int:
        \"\"\"Retorna quantas dicas ainda estão disponíveis\"\"\"
        return max(0, 3 - self.hints_used)
