from PyQt5.uic import loadUi
from PyQt5.QtWidgets import QApplication,QMessageBox,QTableWidget,QTableWidgetItem
from pickle import*

def trouver(): 
    if (w.L1.ischecked()=False )and (w.L2.ischecked()=False):
        w.res.setText("choisir synonyme ou antonyme")
        elif  (w.L1.ischecked()=True  ):
            f=open(".txt","r")
            ch1=f.readline()
            ch=f.readline()
            while(ch!="" and ch1=""):
                ch1=f.readline()
                ch=f.readline()
                if ():
                    w.res.setText(ch","ch1)
               else:
                   w.res.setText("introuvable")
             f.close()
        elif(w.L2.ischecked()=True):
            f1=open(".txt","r")
            ch2=f.readline()
            ch3=f.readline()
            while(ch2="" and ch3=""):
                 ch2=f.readline()
                 ch3=f.readline()
                 if():
                     w.res.setText(ch2,",",ch3)
                else:
                    w.res.setText("introuvable")                 f1.close()
                
def effacer():
        w.z1.clear()
        w.res.clear()
        
        
    
    
    
    
    
app = QApplication([])
w = loadUi (".ui")
w.show()
w.bt1.clicked.connect (trouver)
w.bt3.clicked.connect(f.close)
w.bt2.clicked.connect(effacer)
app.exec_()