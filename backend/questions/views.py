from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.contrib.auth.models import User
from django.core.cache import cache
import json

# Dados temporários em memória (depois usa banco de dados)
user_progress = {}

@api_view(['POST'])
def submit_solution(request, question_id):
    """Verifica solução e calcula XP"""
    
    # Pega dados do usuário
    user_id = request.user.id if request.user.is_authenticated else 1
    user_code = request.data.get('code', '')
    hints_used = request.data.get('hints_used', 0)
    
    # Inicializa progresso do usuário
    if user_id not in user_progress:
        user_progress[user_id] = {'xp': 0, 'level': 1, 'streak': 0}
    
    # Valida solução (para questão de soma)
    def is_correct(code):
        try:
            # Verifica se contém a definição da função
            if 'def somar' not in code:
                return False
            # Verifica se tem return
            if 'return' not in code:
                return False
            # Verifica se tem o operador de soma
            if '+' not in code:
                return False
            return True
        except:
            return False
    
    if is_correct(user_code):
        # Calcula XP com penalidade
        base_xp = 50
        penalty = hints_used * 20
        earned_xp = max(base_xp - penalty, 10)
        
        # Atualiza progresso
        user_progress[user_id]['xp'] += earned_xp
        old_level = user_progress[user_id]['level']
        user_progress[user_id]['level'] = (user_progress[user_id]['xp'] // 200) + 1
        user_progress[user_id]['streak'] += 1
        
        return Response({
            'status': 'success',
            'xp_earned': earned_xp,
            'total_xp': user_progress[user_id]['xp'],
            'level': user_progress[user_id]['level'],
            'streak': user_progress[user_id]['streak'],
            'message': f'🎉 Correto! +{earned_xp} XP'
        })
    else:
        return Response({
            'status': 'failed',
            'message': '❌ Código incorreto! Tente novamente.'
        })

@api_view(['GET'])
def get_hint(request, question_id):
    """Retorna dica baseada no nível"""
    hints_used = int(request.GET.get('hints_used', 0))
    
    hints = [
        "💡 Dica 1: A função precisa de dois parâmetros: a e b",
        "💡 Dica 2: Use o operador + para somar os parâmetros",
        "💡 Dica 3: A função deve retornar o resultado usando 'return'"
    ]
    
    if hints_used >= len(hints):
        return Response({'hint': '⚠️ Você já usou todas as dicas!', 'hints_used': hints_used})
    
    hint = hints[hints_used]
    return Response({'hint': hint, 'hints_used': hints_used + 1})

@api_view(['GET'])
def get_user_stats(request):
    user_id = request.user.id if request.user.is_authenticated else 1
    
    if user_id not in user_progress:
        user_progress[user_id] = {'xp': 0, 'level': 1, 'streak': 0}
    
    return Response({
        'xp': user_progress[user_id]['xp'],
        'level': user_progress[user_id]['level'],
        'streak': user_progress[user_id]['streak']
    })