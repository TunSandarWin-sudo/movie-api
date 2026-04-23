from flask import Flask,request,jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

##################################
# Fake Database
##################################

users = [
 {
   "id":1,
   "username":"admin",
   "password":"1234",
   "email":"admin@gmail.com"
 }
]

movies = [
 {
   "id":1,
   "title":"Avatar",
   "genre":"Sci-Fi",
   "year":"2009",
   "rating":"8.5",
   "description":"A marine enters the world of Pandora.",
   "image":"https://m.media-amazon.com/images/I/61OUGpUfAyL.jpg"
 },

 {
   "id":2,
   "title":"Titanic",
   "genre":"Drama",
   "year":"1997",
   "rating":"7.9",
   "description":"A romance aboard the doomed ship.",
   "image":"https://m.media-amazon.com/images/I/71c05lTE03L.jpg"
 },

 {
   "id":3,
   "title":"Inception",
   "genre":"Action",
   "year":"2010",
   "rating":"8.8",
   "description":"A thief steals secrets through dreams.",
   "image":"https://m.media-amazon.com/images/I/91Rc8cAmnAL.jpg"
 }
]

##################################
# ROUTES
##################################

# LOGIN
@app.route('/login', methods=['POST'])

def login():

 data = request.json

 username = data['username']
 password = data['password']

 for user in users:

   if user["username"] == username and user["password"] == password:

      return jsonify({

       "status":"success",
       "token":"abc123",
       "username":username,
       "email":user["email"]

      })

 return jsonify({
   "message":"Invalid login"
 }),401


##################################

# GET PROFILE

@app.route('/profile/<username>',
methods=['GET'])

def get_profile(username):

 for user in users:

   if user["username"]==username:

      return jsonify(user)

 return jsonify({
   "error":"User not found"
 }),404


##################################

# GET ALL MOVIES

@app.route('/movies',
methods=['GET'])

def get_movies():
 return jsonify(movies)


##################################

# CREATE MOVIE

@app.route('/movies',
methods=['POST'])

def add_movie():

 data=request.json

 new_movie={
   "id":len(movies)+1,
   "title":data["title"],
   "genre":data["genre"]
 }

 movies.append(new_movie)

 return jsonify(new_movie),201


##################################

# UPDATE MOVIE

@app.route('/movies/<int:id>',
methods=['PUT'])

def update_movie(id):

 for movie in movies:

   if movie["id"]==id:

      data=request.json

      movie["title"]=data["title"]
      movie["genre"]=data["genre"]

      return jsonify(movie)

 return jsonify({
   "error":"Not found"
 }),404


##################################

# DELETE MOVIE

@app.route('/movies/<int:id>',
methods=['DELETE'])

def delete_movie(id):

 global movies

 movies = [
  m for m in movies
  if m["id"] != id
 ]

 return jsonify({
  "message":"Deleted"
 })


##################################

if __name__=="__main__":
 app.run(debug=True)