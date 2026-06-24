from flask import Flask, render_template, request, redirect, url_for
import json, requests

app = Flask(__name__)

@app.route('/')
def masukkeindeks():
    alamatserver_ms1_dba = "http://localhost:5051/cars"
    datas_dba = requests.get(alamatserver_ms1_dba)
    rows_dba = json.loads(datas_dba.text)

    alamatserver_ms3_dbb = "http://localhost:5053/cars"
    datas_dbb = requests.get(alamatserver_ms3_dbb)
    rows_dbb = json.loads(datas_dbb.text)

    return render_template('index.html', rows_dba=rows_dba,  rows_dbb=rows_dbb)

@app.route('/ms1')
def ms1():
    servermana='MS1'
    alamatserver = "http://localhost:5051/cars"
    datas = requests.get(alamatserver)
    rows = json.loads(datas.text)
    return render_template('indexms.html', rows=rows,  servermana=servermana, DB='DB-A')

@app.route('/ms2')
def ms2():
    servermana='MS2'
    alamatserver = "http://localhost:5052/cars"
    datas = requests.get(alamatserver)
    rows = json.loads(datas.text)
    return render_template('indexms.html', rows=rows,  servermana=servermana, DB='DB-A')
    

@app.route('/ms3')
def ms3():
    servermana='MS3'
    alamatserver = "http://localhost:5053/cars"
    datas = requests.get(alamatserver)
    rows = json.loads(datas.text)
    return render_template('indexms.html',  rows=rows,servermana=servermana, DB='DB-B')

@app.route('/createcar/<ms>')
def createcar(ms):
    try:
        return render_template('createcar.html', servermana=ms)
    except:
        ms = 'MS1'
        return render_template('createcar.html', servermana=ms)
@app.route('/createcarsave_ms1', methods=['GET','POST'])
def createcarsave_ms1():
    fName = request.form['carName']
    fBrand = request.form['carBrand']
    fModel = request.form['carModel']
    fPrice = request.form['carPrice']
    fdesc = "input from appx to MS1"

    datacar = {
        "carname" : fName,
        "carbrand" : fBrand, 
        "carmodel" : fModel,
        "carprice" : fPrice,
        "description":fdesc
    }
    
    datacar_json = json.dumps(datacar)

    alamatserver = "http://localhost:5051/cars/"
    
    headers = {'Content-Type':'application/json', 'Accept':'text/plain'}

    kirimdata = requests.post(alamatserver, data=datacar_json, headers=headers)

    return redirect(url_for('ms1'))

@app.route('/createcarsave_ms2', methods=['GET','POST'])
def createcarsave_ms2():
    fName = request.form['carName']
    fBrand = request.form['carBrand']
    fModel = request.form['carModel']
    fPrice = request.form['carPrice']
    fdesc = "input from appx to MS2"

    datacar = {
        "carname" : fName,
        "carbrand" : fBrand, 
        "carmodel" : fModel,
        "carprice" : fPrice,
        "description":fdesc
    }
    
    datacar_json = json.dumps(datacar)

    alamatserver = "http://localhost:5052/cars/"
    
    headers = {'Content-Type':'application/json', 'Accept':'text/plain'}

    kirimdata = requests.post(alamatserver, data=datacar_json, headers=headers)

    return redirect(url_for('ms2'))


@app.route('/createcarsave_ms3', methods=['GET','POST'])
def createcarsave_ms3():
    fName = request.form['carName']
    fBrand = request.form['carBrand']
    fModel = request.form['carModel']
    fPrice = request.form['carPrice']
    fdesc = "input from appx to MS3"

    datacar = {
        "carname" : fName,
        "carbrand" : fBrand, 
        "carmodel" : fModel,
        "carprice" : fPrice,
        "description":fdesc
    }
    
    datacar_json = json.dumps(datacar)

    alamatserver = "http://localhost:5053/cars/"
    
    headers = {'Content-Type':'application/json', 'Accept':'text/plain'}

    kirimdata = requests.post(alamatserver, data=datacar_json, headers=headers)

    return redirect(url_for('ms3'))


@app.route('/readcar/<ms>')
def readcar(ms):
    if ms in ['MS1','MS2']:
        alamatserver = "http://localhost:5051/cars"
        datas = requests.get(alamatserver)
        rows = json.loads(datas.text)

        return render_template('readcar.html', rows=rows, servermana=ms, DB='DB-A')

    elif ms in ['MS3']:
        alamatserver = "http://localhost:5053/cars"
        datas = requests.get(alamatserver)
        rows = json.loads(datas.text)
        return render_template('readcar.html', rows=rows, servermana=ms, DB='DB-B')

@app.route('/updatecar/<ms>')
def updatecar(ms):
    ports = {'MS1': 5051, 'MS2': 5052, 'MS3': 5053}
    port = ports.get(ms.upper(), 5051)
    datas = requests.get(f'http://localhost:{port}/cars/').json()
    return render_template('updatecar.html', rows=datas, servermana=ms.upper())

@app.route('/updatecarform/<ms>/<int:car_id>')
def updatecarform(ms, car_id):
    ports = {'MS1': 5051, 'MS2': 5052, 'MS3': 5053}
    port = ports.get(ms.upper(), 5051)
    resp = requests.get(f'http://localhost:{port}/cars/{car_id}')
    car = json.loads(resp.text)
    return render_template('updatecarform.html', car=car, servermana=ms.upper())

@app.route('/updatecarsave/<ms>/<int:car_id>', methods=['GET', 'POST'])
def updatecarsave(ms, car_id):
    ports = {'MS1': 5051, 'MS2': 5052, 'MS3': 5053}
    port = ports.get(ms.upper(), 5051)
    datacar = {
        'carname': request.form['carName'],
        'carbrand': request.form['carBrand'],
        'carmodel': request.form['carModel'],
        'carprice': request.form['carPrice'],
        'description': request.form.get('description', ''),
    }
    requests.put(f'http://localhost:{port}/cars/{car_id}', json=datacar)
    return redirect(url_for('ms' + ms[-1].lower()))

@app.route('/deletecar/<ms>')
def deletecar(ms):
    return render_template('deletecar.html', servermana=ms)

@app.route('/deletecarsave/<ms>', methods=['GET', 'POST'])
def deletecarsave(ms):
    ports = {'MS1': 5051, 'MS2': 5052, 'MS3': 5053}
    port = ports.get(ms.upper(), 5051)
    car_id = request.form.get('carId')
    if car_id:
        requests.delete(f'http://localhost:{port}/cars/{car_id}')
    return redirect(url_for('ms' + ms[-1].lower()))

@app.route('/searchcar')
def searchcar():
    keyword = request.args.get('q', '').strip()
    ms = request.args.get('ms', 'MS1').upper()
    ports = {'MS1': 5051, 'MS2': 5052, 'MS3': 5053}
    port = ports.get(ms, 5051)
    rows = []
    if keyword:
        resp = requests.get(f'http://localhost:{port}/cars/search?q={keyword}')
        rows = json.loads(resp.text).get('data', [])
    return render_template('searchcar.html', rows=rows, query=keyword, servermana=ms)


if __name__ == '__main__':
    
    app.run(
        host = '0.0.0.0',
        debug = 'True'
        )