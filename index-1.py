from PyQt5.uic import loadUi
from PyQt5.QtWidgets import QApplication,QMessageBox,QTableWidget,QTableWidgetItem


def ajout():
    f=open("mot.txt","w")
    f1=open("f_syne.txt","w")
    f2=open("f_anto.txt","w")
    m=form.z1.text()
    n=form.z2.text()
    s=form.z3.text()
    if not (verif(form.z1.text()) and verif(form.z2.text()) and verif(form.z3.text())):
        form.z4.setText("invalide")
    else:
        f.write(m)
        f1.write(m+"="+n)
        f2.write(m+"#"+s)
        form.z4.setText("ajouté!")
        
    f.close()
    f1.close()
    f2.close()
def verif(ch):
    test=True
    i=0
    while i<len(ch) and test:
        if not( "A"<ch[i].upper()<"Z" ):
           test=False
        else:
            i=i+1
    return test

app = QApplication([])
form = loadUi ("indexi.ui")
form.show()
form.bt1.clicked.connect (ajout)
app.exec_()