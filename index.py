from PyQt5.uic import loadUi
from PyQt5.QtWidgets import QApplication,QMessageBox,QTableWidget,QTableWidgetItem
from pickle import*

def affiche():
    form.tabw.setRowCount(0)
    f=open("f_eleves.dat","rb")
    k=0
    test=True
    while(test):
      try:
          e=load(f)
          form.tabw.insertRow(k)
          form.tabw.setItem(k,0,QTableWidgetItem(e["mat"]))
          form.tabw.setItem(k,1,QTableWidgetItem(e["nom"]))
          form.tabw.setItem(k,2,QTableWidgetItem(e["prenom"]))
          form.tabw.setItem(k,3,QTableWidgetItem(e["date"]))
          form.tabw.setItem(k,4,QTableWidgetItem(e["sexe"]))
          form.tabw.setItem(k,5,QTableWidgetItem(str(e["moy"])))
          k=k+1
      except:
          test=False
    f.close()   

app = QApplication([])
form = loadUi ("indexi.ui")
form.show()
form.bt1.clicked.connect (affiche)
app.exec_()