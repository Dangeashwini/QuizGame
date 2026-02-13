from user import User
from admin import Admin
from quizGame import QuizGame
import os
max_level=3
def clearScreen():
    os.system('cls' if os.name=='nt' else 'clear')
def choose_module():
    print('''\n🎓 Please select your module:
          ────────────────────────────────────────────
          1️⃣  General Knowledge 🌍
          2️⃣  Logical Reasoning 🧠
          3️⃣  Science 🔬
          ────────────────────────────────────────────
          ''')
    
    while(True):
        ch=input(" ➡️ Enter your choice(1/2/3):")
        if ch=='1':
            return 'gk'
        elif ch=='2':
            return 'logical'
        elif ch=='3':
            return 'science'
        else:
            print("❌ Invalid choice! Please enter 1,2 or 3")
            

def main():
    user_obj=User("", "", "")
    print("\n✨==== WELCOME TO SMART QUIZ SYSTEM 🎮 ====✨")
    
    
    
    while(True):
        print('''Please select below option:
              ────────────────────────────────────────────
              1️⃣  User Register 
              2️⃣  User Login 
              3️⃣  Admin Login 
              4️⃣  Exit 
              ────────────────────────────────────────────
              ''')
        ch=input(" ➡️ Enter your choice(1/2/3):")
        if(ch=='1'):
            user_obj.register()
            #clearScreen()
        elif(ch=='2'):
            login_result=user_obj.login()
            if(login_result):
                user_obj=login_result
                username=user_obj.username
                player_name=user_obj.name
                
                module=choose_module()
                quiz=QuizGame(username,module,player_name)
                # passed_level=quiz.get_passed_level()
                current_level=quiz.get_user_progress()
                level=current_level+1 if current_level<max_level else max_level
                if(current_level>0):
                    print(f"\n👋 Welcome back, {player_name}!")
                    print(f"📌 You previously completed level {current_level}.")
                    while True:
                        print("\nWhat would you like to do?🤔")
                        print("────────────────────────────────────────────")
                        print(" 1️⃣  Restart from Level 1 🔄")
                        print(" 2️⃣  Continue to Next Level ⏭️")
                        print(f" 3️⃣  Restart Level {current_level} ♻️")
                        print(" 4️⃣  Exit 🚪")
                        print("────────────────────────────────────────────")
                        choice = input(" ➡️  Enter your choice (1/2/3/4): ").strip()
                        if choice == "1":
                            quiz.reset_user_progress(module)
                            level = 1
                            break
                        elif choice == "2":
                            level = current_level + 1 if current_level < max_level else max_level
                            break
                        elif(choice=='3'):
                            level=current_level
                            break
                        elif choice == "4":
                            print("👋 Exiting... Goodbye")
                            return
                        else:
                            print("❌ Invalid choice. Please try again.")
                else:
                    level=1
                
                while(level<=max_level):
                    action=quiz.play_level(level,module)
                    if action =='next':
                        level+=1
                    elif(action=='last_level_passed'):
                        
                        print(f"\n🎉 CONGRATULATIONS, {username}! 🎉")
                        print(f"🏆 You have completed all {max_level} levels!")
                        print("🌟 You are the *SMART QUIZ CHAMPION*! 🌟")
                        
                        while(True):
                            print("\nWhat would you like to do next?")
                            print("────────────────────────────────────────────")
                            print(" 1️⃣ Play Again 🔁")
                            print(" 2️⃣ Next Level (Not Available) 🚫")
                            print(" 3️⃣ View Scores")
                            print(" 4️⃣ Exit 🚪")
                            print("────────────────────────────────────────────")
                            choice = input(" ➡️ Enter your choice (1/2): ").strip()
                            if choice == "1":
                                level = 1
                                break
                            elif(choice=='2'):
                                print("⚠️ No level availabel! You completed the game.")
                                continue
                            elif(choice=='3'):
                                quiz.show_previous_scores()
                            elif(choice=='4'):
                                print("👋 Thanks for playing! Goodbye")
                                return
                            else:
                                print("❌ Invalid choice")
                        continue
                    
                        
                    elif action=='restart':
                        
                        print(f"🔄 Restarting level {module.title()} Level {level}...\n")
                        continue
                    elif action=='exit':
                        quiz.save_user_progress(level,module)
                        print("💾 Progress Saved! Exiting the game...")
                        break
                    else:
                        print(" Exiting game.")
                        break
                
        elif(ch=='3'):
            print("\n🛠️ Admin Login Portal")
            admin=Admin()
            admin.login()
        elif(ch=='4'):
            print("🙏 Thank you for using Smart Quiz System!")
            break
        else:
            print("❌ Invalid choice please try again")
            
        
if __name__ == "__main__":
    main()

