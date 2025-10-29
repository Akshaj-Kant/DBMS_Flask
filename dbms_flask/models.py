from datetime import datetime
from dbms_flask import db, login_manager
from itsdangerous.url_safe import URLSafeTimedSerializer as Serializer
from flask import current_app
from flask_login import UserMixin
from sqlalchemy.orm import relationship
from sqlalchemy import event
from flask_sqlalchemy import SQLAlchemy


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))



class User(db.Model, UserMixin):
    __tablename__="user"
    id=db.Column(db.Integer,primary_key=True)
    name=db.Column(db.String(100),nullable=False)
    email=db.Column(db.String(120),unique=True,nullable=False)
    password=db.Column(db.String(60),nullable=False)
    usertype=db.Column(db.Integer,nullable=False)
    relship1 = relationship('JobSeeker', backref='jobseeker', cascade='all, delete')
    relship2 = relationship('Employer', backref='employer', cascade='all, delete')
    relship3 = relationship('jsr_Skill', backref='jsr_skill', cascade='all, delete')
    relship4 = relationship('jsr_Exp', backref='jsr_exp', cascade='all, delete')
    relship5 = relationship('jsr_Cert', backref='jsr_cert', cascade='all, delete')
    relship6 = relationship('JobOpening', backref='jobopening', cascade='all, delete')
    relship7 = relationship('JobApplicant', backref='jobapplicant', cascade='all, delete')
    relship8 = relationship('jsr_Project', backref='jsr_project', cascade='all, delete')
    
    def get_reset_token(self):
        s=Serializer(current_app.config['SECRET_KEY'])
        return s.dumps({'user_id': self.id})

    
    @staticmethod
    def verify_reset_token(token):
        s = Serializer(current_app.config['SECRET_KEY'])
        try:
            user_id = s.loads(token, max_age=1800)['user_id']
            print(user_id)
        except:
            return None
        return User.query.get(user_id)


    def __repr__(self):
        return f"User('{self.name}', '{self.email}',{self.usertype})"

    def get_id(self):
        return (self.id)

class JobSeeker(db.Model):
    __tablename__="jobseeker"
    id=db.Column(db.Integer,primary_key=True)
    user_id=db.Column(db.Integer,db.ForeignKey('user.id'),unique=True,nullable=False)
    fullname=db.Column(db.String(100),nullable=True)
    gender=db.Column(db.Integer,nullable=True)
    contactno=db.Column(db.String(40),nullable=False)
    city=db.Column(db.String(30),nullable=False)
    dob=db.Column(db.DateTime,nullable=False,default=datetime.utcnow)
    college=db.Column(db.String(100),nullable=False)
    totalexp=db.Column(db.String(30),nullable=False)
    qualification=db.Column(db.String(30),nullable=False)
    
    profession=db.Column(db.String(100),nullable=True)


    def __repr__(self):
        return f"JobSeeker('{self.fullname}')"
    def get_id(self):
        return (self.id)
   


class jsr_Skill(db.Model):
    __tablename__="jsr_skill"
    id=db.Column(db.Integer,primary_key=True)
    user_id=db.Column(db.Integer,db.ForeignKey('user.id'),nullable=False)
    skill=db.Column(db.String(200),nullable=False)
    
    def __repr__(self):
        return f"jsr_Skill('{self.skill}','{self.user_id}')"
    def get_id(self):
        return (self.id)
    
class jsr_Exp(db.Model):
    __tablename__="jsr_exp"
    id=db.Column(db.Integer,primary_key=True)
    user_id=db.Column(db.Integer,db.ForeignKey('user.id'),nullable=False)
    company=db.Column(db.String(200),nullable=False)
    designation=db.Column(db.String(150),nullable=False)
    startyear=db.Column(db.String(30),nullable=True)
    endyear=db.Column(db.String(30),nullable=True)

    def __repr__(self):
        return f"jsr_Exp('{self.company}','{self.user_id}')"
    def get_id(self):
        return (self.id)


class jsr_Cert(db.Model):
    __tablename__="jsr_cert"
    id=db.Column(db.Integer,primary_key=True)
    user_id=db.Column(db.Integer,db.ForeignKey('user.id'),nullable=False)
    certname=db.Column(db.String(100),nullable=False)
    certurl=db.Column(db.String(700),nullable=True)
    
    def __repr__(self):
        return f"jsr_Cert('{self.certname}','{self.user_id}')"
    def get_id(self):
        return (self.id)
    
class Employer(db.Model):
    __tablename__="employer"
    id=db.Column(db.Integer,primary_key=True)
    companyname=db.Column(db.String(100),nullable=False)
    contactno=db.Column(db.String(30),nullable=False)
    email=db.Column(db.String(150),nullable=False)
    city=db.Column(db.String(40),nullable=False)
    industry=db.Column(db.String(100),nullable=False)
    user_id=db.Column(db.Integer,db.ForeignKey('user.id'),unique=True,nullable=False)
    
   
    def __repr__(self):
        return f"Employer('{self.companyname}')"
    def get_id(self):
        return (self.id)

class JobOpening(db.Model):
    __tablename__="jobopening"
    id=db.Column(db.Integer,primary_key=True)
    user_id=db.Column(db.Integer,db.ForeignKey('user.id'),nullable=False)
    title=db.Column(db.String(220),nullable=False)
    description=db.Column(db.String(1000),nullable=False)
    numopening=db.Column(db.Integer,nullable=False)
    totalexp=db.Column(db.String(30),nullable=False)
    skills=db.Column(db.String(200),nullable=False)
    status=db.Column(db.Boolean,nullable=False,default=True)
    dateposted=db.Column(db.DateTime,nullable=False,default=datetime.utcnow)
    relship9 = relationship('JobApplicant', backref='jobapplicant2', cascade='all, delete')
    def __repr__(self):
        return f"JobOpening('{self.skills}')"
    def get_id(self):
        return (self.id)




class JobApplicant(db.Model):
    __tablename__="jobapplicant"
    id=db.Column(db.Integer,primary_key=True)
    job_id=db.Column(db.Integer,db.ForeignKey('jobopening.id'),nullable=False)
    user_id=db.Column(db.Integer,db.ForeignKey('user.id'),nullable=False)

    def __repr__(self):
        return f"JobApplicant('{self.job_id}','{self.user_id}')"
    def get_id(self):
        return (self.id)


    
class jsr_Project(db.Model):
    __tablename__="jsr_project"
    id=db.Column(db.Integer,primary_key=True)
    projname=db.Column(db.String(200),nullable=False)
    description=db.Column(db.String(1000),nullable=False)
    user_id=db.Column(db.Integer,db.ForeignKey('user.id'),nullable=False)

    def __repr__(self):
        return f"jsr_Project('{self.projname}')"
    def get_id(self):
        return (self.id)