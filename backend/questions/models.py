from django.db import models
from django.contrib.auth.models import User

class Question(models.Model):
    DIFFICULTY = [
        ('E', 'Fácil - 50 XP'),
        ('M', 'Médio - 100 XP'),
        ('H', 'Difícil - 200 XP'),
    ]
    
    title = models.CharField(max_length=200)
    description = models.TextField(help_text="Enunciado do problema")
    difficulty = models.CharField(max_length=1, choices=DIFFICULTY)
    base_xp = models.IntegerField(default=50)
    
    # Template de código para o usuário começar
    code_template = models.TextField(default="def solucao():\n    # Escreva seu código aqui\n    pass")
    
    # Código de teste (escondido do usuário)
    test_code = models.TextField(help_text="Código que valida a solução")
    
    # Sistema de dicas progressivas
    hint_level_1 = models.TextField(blank=True, help_text="Dica sutil")
    hint_level_2 = models.TextField(blank=True, help_text="Dica mais direta")
    hint_level_3 = models.TextField(blank=True, help_text="Dica quase resposta")
    
    penalty_per_hint = models.IntegerField(default=20, help_text="Penalidade de XP por dica (%)")
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f'{self.title} ({self.get_difficulty_display()})'
    
    class Meta:
        ordering = ['-created_at']
