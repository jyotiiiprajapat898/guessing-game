
Word=["Mango","Apple", "Elephant","Computer","School","Tiger","Python","Laptop","Cricket","Rainbow"]
hint=["Fruit","Fruit","Animal","Electronic Device","Place to Study","Wild Animal","Programming Language","Electronic Device","Sport","Natural Phenomenon"]
guess_word=["M_n_o","A_p_e","E_e_h_n_","C_m_u_e_","S_h_o_","T_g_r","P_t_o_","L_p_o_","C_i_k_t","R_i_b_w"]
i=0
for i in range(len(Word)):
    print("Your word")
    print(guess_word[i])
    print("hint ->",hint[i])
    for j in range(7):
        guess=input("enter your guess-->")
        if guess in Word[i]:
           b=Word[i].index(guess)
           #print(b)
           guess_word[i] = guess_word[i][:b] + guess + guess_word[i][b+1:]
           print(guess_word[i])
           if guess_word[i]==Word[i]:
            break
        else:
           print("Wrong Guess!")
    if guess_word[i]==Word[i]:
         print("You Win!")
         print("\n")
    else:
         print("You Lose!")
 


