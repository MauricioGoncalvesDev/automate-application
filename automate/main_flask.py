from flask import Flask, render_template, request, redirect, url_for
from markupsafe import escape
import time, json, pyautogui as pg, webbrowser as wbb
pg.PAUSE=1
app = Flask(__name__)


#Função de abrir um Aplicativo pelo win
def abrir(app):
    time.sleep(5)
    pg.press('win')
    pg.write(app)
    pg.press('enter')
    
def abrirSite(app, url):
    time.sleep(3)
    wbb.open(url)


#Página Inicial do AUTOMATE
@app.route('/', methods=['POST','GET'])
def pagInicial():
    
    return render_template('main.html')



#Página de configuração dos Apps para abertura
@app.route('/configurar', methods=['POST','GET'])
def pagConfig():

    with open("automate/appList.json","r", encoding="utf-8") as f:
        dadosJson = json.load(f)     
    checkboxesMarcadas=[]
    
    for listaDeMarcados in dadosJson["salvos"].values():
        for appMarcado in listaDeMarcados:
            checkboxesMarcadas.append(appMarcado)

             
    if request.method == 'POST':
        
        deletar=request.form.get('delete')
        if deletar:
            
            with open("automate/appList.json","r", encoding="utf-8") as f:
                dadosJson = json.load(f)
                
            for app in dadosJson["cadastrados"]:
                if app["nome"] == deletar:
                    dadosJson["cadastrados"].remove(app)
                    break
            
            with open("automate/appList.json", "w", encoding="utf-8") as f:
                json.dump(dadosJson, f, ensure_ascii=False, indent=4)
                
            return redirect(url_for('pagConfig'))      
            
                
                
                
        escolhidos = request.form.getlist('apps')
        dadosJson["salvos"] = {"padrao": [], "site": []}
               
        for appMarcado in escolhidos:
            for appInfo in dadosJson["cadastrados"]:
                
                if appInfo["nome"] == appMarcado:
                    
                    if appInfo["tipo"] == "padrao":
                        dadosJson["salvos"]["padrao"].append(appMarcado)
                        
                    elif appInfo["tipo"] == "site":
                        dadosJson["salvos"]["site"].append(appMarcado)
            
      
        with open("automate/appList.json", "w", encoding="utf-8") as f:
            json.dump(dadosJson, f, ensure_ascii=False, indent=4)
            
        return redirect(url_for('pagInicial'))

    return render_template('config.html', checkboxesMarcadas=checkboxesMarcadas, dadosJson=dadosJson)




@app.route('/cadastrar', methods=['POST','GET'])
def pagCadasro():
    
    if request.method == 'POST':
        
        cadastroNovo={"nome": "", "tipo": "", "url": ""}
        
        cadastroNovo["nome"] = request.form.get('nome', type=str)
        cadastroNovo["tipo"] = request.form.get('tipoCadastro', type=str)
        cadastroNovo["url"] = request.form.get('url', type=str)
        
        
        with open("automate/appList.json","r", encoding="utf-8") as f:
            dadosJson = json.load(f) 
            
        dadosJson["cadastrados"].append(cadastroNovo)
        
        with open("automate/appList.json", "w", encoding="utf-8") as f:
            json.dump(dadosJson, f, ensure_ascii=False, indent=4)
        
        
        return redirect(url_for('pagConfig'))
    
    
    
    return render_template('cadastro.html')
    


#Botão que abre os Apps, não precisa mostrar nada de página
@app.route('/abrir', methods=['POST', 'GET'])
def abrirApps():

    with open("automate/appList.json", "r", encoding="utf-8") as f:
        dadosJson = json.load(f)

    # for listaDeApps in dadosJson["salvos"].values():
    #     for appDaLista in listaDeApps:
    #         abrir(appDaLista)
            
    for appsPadrao in dadosJson["salvos"]["padrao"]:
        abrir(appsPadrao)

    for site in dadosJson["salvos"]["site"]:
        for appsInfo in dadosJson["cadastrados"]:
            if appsInfo["nome"] == site:
                url = appsInfo["url"]
                
        abrirSite(site,url)
        
    


    return '', 204





if __name__ == '__main__':
    app.run(debug=True)