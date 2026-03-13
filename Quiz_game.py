# -*- coding: utf-8 -*-
"""
Created on Fri Mar 13 23:23:56 2026

@author: Afra
"""

#---Quiz game----
def quiz_game():
    qa={"What is 2+2?":"4","Python is a snake? (YEs/No)":"yes","I have a head and atail but no body?" : "coin"}
    score=0
    for q,a in qa.items():
        if input(q+" ").strip().lower()==a:
            score +=1
    print(f"Final score:{score}/{len(qa)}")

quiz_game()    