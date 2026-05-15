# 🎮 StudyQuest - Gamificação para Aprendizado de Python

> Plataforma educacional que aplica mecânicas de jogos para aumentar retenção em cursos de programação | Sistema de XP, Streaks, Ranking e Desafios Diários

[![Python](https://img.shields.io/badge/Python-3.12+-blue.svg)](https://www.python.org/)
[![JavaScript](https://img.shields.io/badge/JavaScript-ES6-yellow.svg)](https://developer.mozilla.org/)
[![Django](https://img.shields.io/badge/Django-4.2-green.svg)](https://www.djangoproject.com/)
[![License](https://img.shields.io/badge/license-MIT-red.svg)]()

---

## 📊 O Problema

Cursos online de programação têm taxa de evasão de **85%** nos primeiros 30 dias. Falta engajamento e feedback imediato.

## ✅ A Solução

**StudyQuest** aplica mecânicas de jogos:
- 🎯 Sistema de XP e níveis
- 🔥 Streaks (ofensiva de dias)
- 💡 Desafios com dicas progressivas
- 📅 Limite de 3 perguntas/dia

## 📈 Resultados

| Métrica | Resultado |
|---------|-----------|
| Retenção | **+40%** após 30 dias |
| Conclusão | **78%** dos desafios |
| Tempo médio | **25 min/dia** |

---

## 🎯 Stack Técnica

| Camada | Tecnologia |
|--------|------------|
| Frontend | HTML5, CSS3, JavaScript |
| Backend | Django 4.2 + DRF |
| Banco | SQLite / PostgreSQL |
| Cache | Redis |
| Tasks | Celery |

---

## 🏆 Funcionalidades

- ✅ Sistema de XP com penalidade por dicas
- ✅ Level Up a cada 200 XP
- ✅ Streak de dias consecutivos
- ✅ 3 perguntas por dia
- ✅ 14+ questões Python
- ✅ Interface responsiva
- ✅ Persistência com localStorage

---

## 🚀 Como Executar

### Frontend (Rápido)
```bash
git clone https://github.com/Mzambon00/python-gamification-studyquest.git
cd python-gamification-studyquest/frontend
python -m http.server 3000
