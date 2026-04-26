AUUTHENTICATION
1.Verifies users identity
2.example-login with username/password
3.we have sevral methods for authentication

Method:
1.password -based login
2.OTP(email/spam)
3.OAuth(google login)
4.JWT tokens

How authentication works step by step flow:
1. User provides credentials.(username/pass,OTP,etc)
2. Server Verifies credentials.(compare with db /external provider)
3. Server generates proof of authentication(sesion/token)
4. Client sends that proof with every request.
5. Server validates proof.-->grant access.


Types of Authentication:
1.password based: flow username +password ==server checks hashed password(Never store password in plain text store it in hashed format ).
2.Session based authentication.
flow: a).user logs in.
      b).Stores session ID in DB
      c).Stores session id in DB
      d).Sends session ID as cookie
   Client ----> Cookie(session_id)
   Server ----> Validate session ----> Allow

3. Token - Based authentication.




