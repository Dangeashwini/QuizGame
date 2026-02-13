import os
class Admin:
    def __init__(self, username="admin", password="admin123"):
        self.username = username
        self.password = password
        self.modules_folder = "modules"
        if not os.path.exists(self.modules_folder):
            os.makedirs(self.modules_folder)

    def verify_password(self, pwd):
        
        
        return pwd == self.password
    
    
    def login(self):
        pwd=input("Enter admin password:")
        if self.verify_password(pwd):
            print("✅ Admin Login Successful!")
            self.admin_menu()
        else:
            print("❌ Invalid password!")
            
    def admin_menu(self):
        while(True):
            print('''=== Admin Menu ===
                  1️⃣  View Questions
                  2️⃣  Add Question
                  3️⃣  Delete Question
                  4️⃣  Update Question
                  5️⃣  Search Question
                  6️⃣  Exit
                  '''
                  )
            ch=input("Enter your choice:")
            if(ch=='1'):
                self.manager.view_questions()
            elif(ch=='2'):
                self.manager.add_question()
            elif(ch=='3'):
                self.manager.delete_question()
            elif(ch=='4'):
                self.manager.update_question()
            elif(ch=='5'):
                self.manager.search_question()
            elif(ch=='6'):
                print("Thank you for using admin panel!")
                break
            
            else:
                print("❌ Invalid choice! Try again")
    
   
    def select_file(self):
            module=input("Enter module name (gk/logical/science):").lower().strip()
            level=input("Enter level (1/2/3):").strip() 
            return os.path.join("modules", f"{module}_level{level}.txt")
        
    def view_questions(self,filename=None):
        if not filename:
            filename=self.select_file()
        try:
                
            with open(filename,'r',encoding='utf-8') as fp:
                lines=fp.readlines()
                if not lines:
                    print("No question found!")
                    return
                for i in range(len(lines)):
                    print(f"{i+1}. {lines[i].strip()}")
        except FileNotFoundError:
            print("❌ File not found! Please check the module and level.")
                    
                    
    def add_question(self):
            filename=self.select_file()
            question=input("Enter question:")
            options=[input(f"Option {opt}:") for opt in ['A','B','C','D']]
            answer=input("Enter correct answer (A/B/C/D):").upper()
            with open(filename,'a') as fp:
                fp.write(f"{question}|{answer}|{'|'.join(options)}\n")
                print("✅ Question added successfully!")
        
    def delete_question(self):
            filename=self.select_file()  
            with open(filename,'r',encoding='utf-8') as fp:
                lines=fp.readlines()
            self.view_questions(filename)
            que_num=int(input("Enter question number to deleted:"))
            if 0<=que_num-1<len(lines):
                lines.pop(que_num-1)
                with open(filename,'w') as fp:
                    fp.writelines(lines)
                print("✅ Question deleted successfully!") 
            else:
                print("❌ Invalid question number!")
    def update_question(self):
            filename=self.select_file()
            try:
                with open(filename,'r',encoding='utf-8') as fp:
                    lines=fp.readlines()
                if not lines:
                    print("No questions found!")
                    return
                self.view_questions(filename)
                que_num=int(input("Enter question number to update:"))
                if(0<=que_num-1<len(lines)):
                    question=input("Enter new question:")
                    options=[input(f"Option {opt}:") for opt in ['A','B','C','D']]
                    answer=input("Enter correct answer (A/B/C/D):").upper()
                    lines[que_num-1]=f"{question}|{answer}|{'|'.join(options)}\n"
                    with open(filename,'w', encoding='utf-8') as fp:
                        fp.writelines(lines)
                    print('✅ Question updated successfully!')
                else:
                    print("❌ Invalid question number!")
            except FileNotFoundError:
                print(f"File not found! Please check module and level: {filename}")
                
    def search_question(self):
            filename=self.select_file()
            que_num=input("Enter question number to search:")
            with open(filename,'r',encoding='utf-8') as fp:
                lines=fp.readlines()
                if(0<=int(que_num)-1<len(lines)):
                    print(lines[int(que_num)-1].strip())
                else:
                    print("❌ Invalid question number!")
            
        
                    
                                