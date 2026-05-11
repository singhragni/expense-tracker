
#*******************************************************************************

Start a new Claude session
Rename the session to  ----database setup
Pull the most recent code - git Pull  origin main
Create and switvh to new branch - git checkout -b feaure/database-setup
Create Spec document manually
Review the spec document
Save the spec document in .claude/specs folder by the name of 01-database-setup01
Enter Plan mode and create a plan based in the spec document
    Read .claude/spec/01-database-specs-setup.md and the existing .database/db.py and 
Implemnt the plan - review edits Manually 
validagte the implmentation againsgt the spec document 
Iterate it required
commit the changes
git add
git commit -m 'database setup '
Push the code to github git push origin feature/satabase-setup
create and merge the PR
Checkout to the main branch - git checkout main
delete the feature branch - git branch -D feature/database-setup


#********************************************************************************

#-------------------------------------

How to write plan create parllele subagents
    - Read .claude/spec/.data.md and come up with on implemntaion plan for adding the backned routes 

    While implementing the plan into code , split the work across 3 parallele subagents - subagent-1 :Implementing the trasction history routes -subagent 2 : Implementing the summaro stats route - subagent 3"Implement the category breakdown routes . each subagent should only modified its assigned section in app.py 


It will run three parllel trigger , while other should be not trigger 

- it logging user 

//  this wht we need ---------
 
 // custom  sub agent 
 ------------------
.claude/agents/ 

they are two types 
 - projects level
 - personal level 

 How to trigger they 
 - automatiiclly based on out description 
 - We manually trigger the subagent 
 

 -------
 cutome SubAgent 
 -- 
---------
proceess 
- get new branch 
git swith cto new branch 
- 

before pushing the code we do testing first -> self code Review 
Testing - > /test-feature  two subagent will start 
    - Test Writer
    - Test Runner

Seld Code Review  /code-review-feature
Seld code Review 
    - Security Review 
    - Code Quality Review /code-review-feature



Summaries u can see later on -

