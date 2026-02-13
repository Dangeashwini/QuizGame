import os
import random
class QuizGame:
    def __init__(self,username,module,player_name):
        self.username=username
        self.module=module
        self.player_name = player_name
        self.progress_file="progress.txt"
        self.score_file="scores.txt"
        self.modules = ["gk", "logical", "science"]
        self.max_level = 3
        self.score=0
        
    def get_user_progress(self):
        try:
            with open("progress.txt",'r') as fp:
                for line in fp:
                    if not line.strip():
                        continue
                    parts=line.strip().split(", ")
                    if len(parts)!=3:
                        continue
                    uname,mod,level =parts
                    if uname==self.username and mod==self.module:
                        return int(level)
        except FileNotFoundError:
            pass
        return 0
    
    
    def save_user_progress(self,level,module):
        updated=False
        lines=[]
        current_level=0
        try:
            with open("progress.txt",'r') as fp:
                lines=fp.readlines()
        except FileNotFoundError:
            pass
        for i in range(len(lines)):
            line=lines[i].strip()
            if not line or ", " not in line:
                continue
            parts=line.split(", ")
            if len(parts)!=3:
                continue
            uname,mod,lvl=parts
            if uname==self.username and mod==module:
                if level>=current_level:
                    lines[i]=f"{self.username}, {module}, {level}\n"
                updated=True
                break
                
        if not updated:
            lines.append(f"{self.username}, {module}, {level}\n")
        with open("progress.txt",'w') as fp:
            fp.writelines(lines)
        
    def load_questions(self,module,level):
        folder='modules'
        filename=f"{module.lower()}_level{level}.txt"
        filepath=os.path.join(folder,filename)
        questions=[]
        try:
            with open(filepath,'r',encoding='utf-8', errors='ignore') as fp:
                for line in fp:
                    seperator=line.strip().split("|")
                    if(len(seperator)==6):
                        question,answer, *options=seperator
                        questions.append({"question":question, "answer":answer, "options":options})
        except FileNotFoundError:
            print(f"❌ File {filepath} not found!")
            return []
        random.shuffle(questions)
        return questions
    
    def get_passed_level(self):
        passed_level=[]
        try:
            with open("scores.txt","r") as fp:
                for line in fp:
                    parts=line.strip().split(",")
                    if len(parts)!=4:
                        continue
                    uname,level_str,score_str=parts
                    if uname!=self.username:
                        continue
                    score,total=map(int,score_str.split("/"))
                    if score/total>=0.6:
                        if "_" in level_str:
                            module_name,level_part=level_str.split("_",1)
                            try:
                                
                                level_num=int(''.join(filter(str.isdigit,level_part)))
                            except ValueError:
                                continue
                        
                            passed_level.append((module_name,level_num))
        except FileNotFoundError:
            pass
        return passed_level
            
    def play_level(self,level,module):
        questions=self.load_questions(module,level)
        if not questions:
           return "no_questions"
        
        print(f"\n🚀 {module.title()} Level {level} — START! 🎉 Good Luck, {self.player_name}! 🤞\n")
        score=0
        i=1
        for que in questions:
            print(f"Q{i}. {que['question']}")
            for opt in que["options"]:
                print(f" ➡️  {opt}")
            i += 1
            
            try:
                while(True):
                    ans=input("🔎 Enter your answer (A/B/C/D):").strip().upper()
                    if ans not in ['A','B','C','D']:
                        print("⚠️  Invalid option! Choose only A, B, C, or D.")
                        continue
                    break
                    
                if(ans==que["answer"]):
                    print("✅ Correct!\n")
                    score+=1
                else:
                    print(f"❌ Wrong! Correct answer was: ⭐ {que['answer']}\n")
            except ValueError as e:
                print(e)
        percent=(score/len(questions))*100 
        print(f"\n📊 Your Score: 🎯 {score}/{len(questions)} ({percent:.2f}%)\n") 
        self.save_score(module,level,score,len(questions))
        if(score==len(questions)):
            print(f"🎉 Congratulations! You passed level {level} of {module.title()} 🏆\n")
            self.save_user_progress(level,module)
            if(level==3):
                return "last_level_passed"
        else:
            print(f"😞 You failed level {level}.\n")
        while(True):
            print("\nWhat would you like to do next? 🤔")
            print("────────────────────────────────────────────")
            print(" 1️⃣  Restart Level 🔄")
            print(" 2️⃣  Next Level ⏭️")
            print(" 3️⃣  Exit Game 🚪")
            print("────────────────────────────────────────────")
            ch=input("➡️ Enter your choice(1/2/3): ")
            if ch=="1":
                return "restart"
            elif ch=="2":
                if score==len(questions):
                    return "next"
                else:
                    print("\n⚠️ You cannot play next level without passing the current level.\nPlease try again.")
                
            elif(ch=='3'):
                print("👋 Exiting game....")
                return "exit_no_progress"
            else:
                print("❌ Invalid choice! Please enter 1, 2 or 3.")
    
    def start(self):
        current_level=self.get_user_progress()
        print(f"👋 Welcome back, {self.player_name}! 😊\n")
        if current_level == 0:
            print("🆕 You must complete Level 1 to unlock next levels.\n")
        else:
            print(f"📌 You completed Level {current_level}. You can continue from Level {current_level+1}.\n")

        while(True):
            print("\n🤔 What would you like to do?")
            print("────────────────────────────────────────────")
            print(" 1️⃣ Restart from Level 1 🔄")
            print(f" 2️⃣  Continue to Level {current_level + 1} ⏭️")
            print(" 3️⃣ View Previous Scores 📜")
            print(" 4️⃣ Exit 🚪")
            ch=input(" ➡️ Enter your choice(1/2/3/4):")
            if(ch=='1'):
                level=1
            elif(ch=='2'):
                if current_level == 0:
                    print("⚠️ You have not completed Level 1 yet. Please finish it first.")
                    continue
                level = current_level + 1
            elif(ch=='3'):
                self.show_previous_scores()
                continue
            elif(ch=='4'):
                print("👋 Thank you for playing! See you again! ✨")
                break
            else:
                print("❌ Invalid choice! Please try again.")
                continue
            
            while(True):
                result=self.play_level(level,self.module)
                if result=='next':
                    level+=1
                elif result=='restart':
                    continue
                elif result in ('exit', 'exit_no_progress'):
                    print("👋 Exiting the game. Progress saved.")
                    break
            break
                

            
                    
    def save_score(self,module,level,score,total):
        try:
            with open("scores.txt",'a') as fp:
                fp.write(f"{self.player_name},{module}_level{level},{score}/{total}\n")
        except Exception as e:
            print("❌ Cannot save score",e)
            
            
    def show_previous_scores(self):
        try:
            with open("scores.txt",'r') as fp:
                print(f"\n📘 ----Your previous scores ----")
                user_scores=[]
                for line in fp:
                    line=line.strip()
                    if not line or "," not in line:
                        continue
                    parts = [p.strip() for p in line.split(",")]

                    if len(parts)!=3:
                        continue
                    pname,level,score=parts
                    if pname==self.player_name:
                        user_scores.append((level,score))
            print("\n📘 ==== YOUR SCORE HISTORY ====\n")

            if not user_scores:
                print("📭 No score found.")
                return
            def extract_module_level(lvl):
                module,lvl_part=lvl.split("_",1)
                num = int("".join(filter(str.isdigit, lvl_part)))
                return module, num
            user_scores.sort(key=lambda x: extract_module_level(x[0]))
            
            current_module=None
            total_score=0
            total_question=0
            for level, score in user_scores:
                module, lvl_num = extract_module_level(level)
                sc, tot = map(int, score.split("/"))
                total_score+=sc
                total_question+=tot

                # Print module heading once
                if module != current_module:
                    current_module = module
                    print(f"\n📂 **{module.upper()} MODULE**")
                    print("────────────────────────────")

                print(f"⭐ Level {lvl_num}:  {score}")

            print("\n===============================")
            print("🏁 FINAL SCORE SUMMARY")
            print("===============================")
            percent = (total_score / total_question) * 100 if total_question> 0 else 0
            
            print(f"👤 Player: {self.player_name}")
            print(f"📊 Total Score: {total_score}/{total_question}")
            print(f"📈 Overall Accuracy: {percent:.2f}%")
            print("===============================\n")
                
            
                
        except FileNotFoundError:
            print("📭 No scores found.")
    
    def get_current_level(self):
        try:
            with open("progress.txt",'r') as fp:
                for line in fp:
                    if line.strip():
                        uname,lvl=line.strip().split(", ")
                        if uname==self.username:
                            return int(lvl)
    
        except FileNotFoundError:
            return None
        except ValueError:
            return None
        return None
            
    def reset_user_progress(self,module=None):
        lines=[]
        with open("progress.txt",'r') as fp:
            lines=fp.readlines()
        with open("progress.txt",'w') as fp:
            for line in lines:
                if not line.strip():
                    continue
                uname,mod, _=line.strip().split(", ")
                if uname==self.username and (module is None or mod==module):
                    continue
                fp.write(line) 
        print("\n♻️ Your progress has been reset. Starting fresh from Level 1 🔰\n")

