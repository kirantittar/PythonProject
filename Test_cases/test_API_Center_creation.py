from Utilities.API import APIClient

client=APIClient()


--this is GET method
def test_get_user():
    response=client.get(f"{BASE.URL}/users/2")
    assert response.status_code == 200
    data=response.json()
    assert 'data' in data


--this is POST method

def test_create_user():

    payload ={
        "name":"kiran",
        "age":25
    }
    response=client.post( f"{BASE.URL}/users",data=payload)
    assert response.status_code ==201

    data=response.json()

    assert data['name']=='kiran'
    assert data['age']==25

--this is PUT method

def test_update_user():
    payload = {
        "name":"AJ",
        'age':89
    }
    response=client.put(f" {BASE.URL}/users/2",data=payload)
    assert response.status_code ==201

    data=response.json()

    assert data['name']=='AJ'
    assert data['age']==89

--this is PATCH method

def test_partial_update_user():

    payload ={
        'name':'Kiran Tittar'
    }

    response=client.patch(f" {BASE.URL}/users/2",data=payload)

    assert response.status_code ==200

    data=response.json()

    assert data['name']=="Kiran Tittar"