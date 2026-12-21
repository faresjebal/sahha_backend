"""Rebuild the bilingual university talk from the actual project and capture.

One visible sequence, no appendices after the closing slide. Sources, timing,
school-brief coverage and technical validation stay outside audience slides.
"""
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from hashlib import sha256
from html import escape
from pathlib import Path
from types import SimpleNamespace
from zipfile import ZipFile, ZIP_DEFLATED, ZIP_STORED
import base64
import io
import json
import math
import posixpath
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
from PIL import Image

import build_presentation_theme as theme
from presentation_content import REQUIREMENTS

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / 'docs/internship/presentation/university-revision'
OUT = Path(r'C:\Users\LENOVO\Desktop\Sahha-Presentations\University-Final')
CAPTURE = OUT.parent/'Requirements-Revision/Cloud-Evidence/FULL-WALKTHROUGH-C5LgAt'
RECEIPT = json.loads((CAPTURE/'walkthrough.json').read_text(encoding='utf-8'))
assert RECEIPT['allUseCasesCaptured'] and RECEIPT['allUserTypesCaptured'] and RECEIPT['syntheticOnly']
C = theme.C
TIMES = [10,18,22,18,20,15,20,20,15,25,20,25,30,25,30,30,12,12,18,12,120,18,15,15,5]
VIDEO_BUDGET = [('UC-01',12),('UC-02',28),('UC-03',18),('UC-05',12),('UC-06',20),('UC-07',18),('UC-08',12)]
assert sum(VIDEO_BUDGET[i][1] for i in range(len(VIDEO_BUDGET))) == 120
assert sum(TIMES) <= 570
P, A, R, PKG = theme.P, theme.A, theme.R, theme.PKG


def tr(language, en, fr):
    return en if language == 'en' else fr


def digest(file):
    return sha256(Path(file).read_bytes()).hexdigest()


@dataclass
class Page:
    language: str
    key: str
    title: str
    section: str
    notes: str
    dark: bool = False

    def __post_init__(self):
        self.scene = theme.Slide(self.title, self.dark)
        self.extra = []
        self.boxes = []
        self.texts = []
        self.scene.label(64, 35, self.section)
        if self.key not in ('intro', 'closing'):
            self.text(64, 80, 1152, 110, self.title, 46, serif=True)

    def text(self, x, y, w, h, value, size=25, color=None, serif=False, bold=False, center=False):
        lines = theme.wrap(value, w-8, size, serif, bold)
        used = len(lines)*size*1.20
        assert used <= h, (self.language, self.key, 'text height', value, used, h)
        assert x >= 0 and y >= 0 and x+w <= 1280 and y+h <= 720, (self.key, value)
        self.texts.append(value)
        self.boxes.append({'x':x,'y':y,'w':w,'h':h,'text':value})
        color = color or (C['ivory'] if self.dark else C['text'])
        family = 'Georgia' if serif else 'Arial'
        for i, line in enumerate(lines):
            anchor = 'middle' if center else 'start'
            px = x+w/2 if center else x
            self.extra.append(f'<text x="{px}" y="{y+size+i*size*1.20}" fill="#{color}" font-family="{family}" font-size="{size}" font-weight="{700 if bold else 400}" text-anchor="{anchor}">{escape(line)}</text>')

    def rect(self, x, y, w, h, fill=None, stroke=None, radius=16):
        self.extra.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="#{fill or C["white"]}" stroke="#{stroke or C["line"]}"/>')

    def line(self, x, y, x2, y2, arrow=False, dashed=False, color=None):
        color = color or C['muted']
        self.extra.append(f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y2}" stroke="#{color}" stroke-width="2"'+(' stroke-dasharray="6 5"' if dashed else '')+'/>')
        if arrow:
            angle = math.atan2(y2-y, x2-x)
            pts = [(x2-9*math.cos(angle-a), y2-9*math.sin(angle-a)) for a in (.48,-.48)]
            self.extra.append(f'<polyline points="{pts[0][0]},{pts[0][1]} {x2},{y2} {pts[1][0]},{pts[1][1]}" fill="none" stroke="#{color}" stroke-width="2"/>')

    def card(self, x, y, w, h, heading, body, dark=False, size=25):
        self.rect(x,y,w,h,C['teal'] if dark else C['white'],C['teal'] if dark else C['line'])
        compact=h<=140
        heading_size=21 if compact else 27
        heading_lines = theme.wrap(heading,w-44,heading_size,True)
        height = len(heading_lines)*heading_size*1.20
        self.text(x+22,y+(14 if compact else 22),w-44,height+2,heading,heading_size,C['ivory'] if dark else C['text'],serif=True)
        top = y+height+(26 if compact else 48)
        self.text(x+22,top,w-44,h-(top-y)-(12 if compact else 18),body,size,C['mint'] if dark else C['muted'])

    def caption(self, en, fr):
        self.text(64,628,1152,25,tr(self.language,en,fr),17,C['mint'] if self.dark else C['muted'])

    def screenshot(self, x,y,w,h,relative,crop=None):
        source = CAPTURE/relative
        assert source.resolve().is_relative_to(CAPTURE.resolve()) and source.is_file()
        encoded = base64.b64encode(source.read_bytes()).decode('ascii')
        view = ' '.join(map(str,crop or (0,0,1920,1080)))
        self.extra.append(f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="{view}" preserveAspectRatio="xMidYMid meet"><image width="1920" height="1080" href="data:image/png;base64,{encoded}"/></svg>')
        self.extra.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="none" stroke="#{C["line"]}"/>')

    def actor(self,x,y,label):
        self.extra.append(f'<circle cx="{x}" cy="{y}" r="11" fill="none" stroke="#{C["text"]}" stroke-width="2"/>')
        for a,b,c,d in [(x,y+11,x,y+48),(x-20,y+25,x+20,y+25),(x,y+48,x-19,y+70),(x,y+48,x+19,y+70)]:
            self.line(a,b,c,d)
        self.text(x-102,y+80,204,72,label,20,center=True)

    def usecase(self,x,y,w,label):
        self.extra.append(f'<ellipse cx="{x+w/2}" cy="{y+35}" rx="{w/2}" ry="35" fill="#{C["white"]}" stroke="#{C["muted"]}" stroke-width="1.5"/>')
        lines = theme.wrap(label,w-34,21)
        self.text(x+15,y+35-len(lines)*12.6,w-30,len(lines)*25.2+2,label,21,center=True)

    def entity(self,x,y,w,title,fields):
        self.rect(x,y,w,120)
        self.text(x+15,y+12,w-30,32,title,23,bold=True)
        self.line(x,y+49,x+w,y+49,color=C['line'])
        self.text(x+15,y+60,w-30,54,fields,18,C['muted'])

    def svg(self,number,total):
        self.scene.line(64,673,1216,673,C['teal'] if self.dark else C['line'])
        self.scene.text(64,687,1040,'SAHHA  /  '+tr(self.language,'ENGINEERING INTERNSHIP','STAGE INGÉNIEUR'),11,C['mint'] if self.dark else C['muted'])
        self.scene.text(1145,684,72,f'{number:02d} / {total:02d}',13,C['mint'] if self.dark else C['muted'])
        base = theme.svg(self.scene)
        return base[:-6]+''.join(self.extra)+'</svg>'


def build(language):
    pages = []
    t = lambda en,fr: tr(language,en,fr)
    sections = [t('Introduction · Healthcare web platform','Introduction · Plateforme web de santé'),t('1 · Project context','1 · Cadre du projet'),t('2 · Requirements analysis','2 · Analyse des besoins'),t('3 · Technology choices','3 · Choix technologiques'),t('4 · Architecture and design','4 · Architecture et conception'),t('5 · Implementation and demonstration','5 · Réalisation et démonstration'),t('Conclusion and perspectives','Conclusion et perspectives')]
    def page(key,en,fr,section,notes_en,notes_fr,dark=False):
        p=Page(language,key,t(en,fr),sections[section],t(notes_en,notes_fr),dark)
        pages.append(p)
        return p

    p=page('intro','Sahha','Sahha',0,
        'Sahha is a web platform for healthcare organisation management and medical collaboration. My internship connects the administrative patient journey, clinical care and controlled information sharing in one application.',
        'Sahha est une plateforme web de gestion des structures de santé et de collaboration médicale. Mon stage relie le parcours administratif du patient, les soins et le partage maîtrisé des informations dans une même application.',True)
    p.text(60,171,760,143,'Sahha',116,serif=True)
    p.text(68,340,820,110,t('A connected patient journey.\nControlled medical collaboration.','Un parcours patient coordonné.\nUne collaboration médicale maîtrisée.'),35)
    p.line(68,490,160,490,color=C['copper'])
    p.text(68,522,930,38,'Mohamed Fares Jebali · Peregrine IT · ESPRIT',23,C['mint'])
    p.text(68,568,850,32,t('Engineering internship · July–September 2026','Stage ingénieur · Juillet–septembre 2026'),21,C['ivory'])
    theme.constellation(p.scene,1050,340,.72)

    p=page('company','Peregrine IT: custom web applications','Peregrine IT : des applications web sur mesure',1,
        'Peregrine IT is a small startup in Bekalta, Tunisia, developing web applications to client requirements. My two-month internship, supervised by Zouaii Tarek, covers requirements analysis, application design, full-stack development and cloud deployment. Sahha applies that approach to healthcare coordination.',
        'Peregrine IT est une petite startup de Bekalta, en Tunisie, spécialisée dans les applications web sur mesure. Mon stage de deux mois, encadré par Zouaii Tarek, couvre l’analyse des besoins, la conception, le développement full-stack et le déploiement cloud. Sahha applique cette démarche à la coordination des soins.')
    p.card(64,230,548,350,t('The company','L’entreprise'),t('Custom web development\n\nSolutions built around client needs\n\nBekalta, Tunisia','Développement web sur mesure\n\nSolutions adaptées aux besoins clients\n\nBekalta, Tunisie'),size=25)
    p.card(640,230,576,350,t('My internship assignment','Ma mission de stage'),t('Analyse, design and deliver Sahha\n\nFull-stack development and deployment\n\nSupervisor: Zouaii Tarek','Analyser, concevoir et livrer Sahha\n\nDéveloppement full-stack et déploiement\n\nEncadrant : Zouaii Tarek'),True,size=25)

    p=page('problem','One patient. Several professionals.','Un patient. Plusieurs intervenants.',1,
        'A patient moves from reception to a doctor and sometimes to a second specialist. The challenge is to maintain continuity between appointments, consultation and collaboration. Administrative staff need scheduling information; doctors need the authorised clinical context. The platform must connect these activities without making the entire medical record accessible to everyone.',
        'Un patient passe du secrétariat au médecin, puis parfois à un second spécialiste. L’enjeu est d’assurer la continuité entre rendez-vous, consultation et collaboration. Le secrétariat a besoin des informations administratives ; les médecins ont besoin du contexte clinique autorisé. La plateforme relie ces activités tout en maîtrisant l’accès au dossier médical.')
    p.text(64,235,1125,115,t('How do we coordinate care while keeping\nmedical information confidential?','Comment coordonner les soins tout en\nprotégeant les informations médicales ?'),37,serif=True)
    for i,(a,b) in enumerate([(t('Reception','Secrétariat'),t('Patient identity and visits','Identité et rendez-vous')),(t('Care','Soins'),t('Consultation and follow-up','Consultation et suivi')),(t('Collaboration','Collaboration'),t('Useful, authorised information','Informations utiles et autorisées'))]):
        p.card(64+i*392,410,368,182,a,b,i==2,size=24)

    p=page('existing','From a visual prototype to a working platform','Du prototype visuel à la plateforme intégrée',1,
        'The starting point was a React prototype with a consistent interface and dedicated role workspaces. However, simulated data could not establish business consistency or persistent operations. I retained its visual identity and connected it to business services, transactional data and backend access rules. This is the actual project baseline studied during the internship.',
        'Le point de départ était un prototype React avec une interface cohérente et des espaces par rôle. Les données simulées ne garantissaient toutefois ni la cohérence métier ni la persistance. J’ai conservé cette identité visuelle pour la relier aux services métier, aux données transactionnelles et aux règles d’accès du backend.')
    headings=[t('Initial baseline','Existant initial'),t('Analysis','Analyse'),t('Sahha contribution','Apport de Sahha')]
    rows=[(t('Role-based React screens','Écrans React par rôle'),t('A coherent interface','Une interface cohérente'),t('Design preserved','Design conservé')),(t('Simulated data','Données simulées'),t('No persistent business state','Pas de persistance métier'),t('APIs and databases','API et bases de données')),(t('Separate visual workflows','Parcours visuels séparés'),t('Rules to connect across roles','Règles à relier entre rôles'),t('A complete patient journey','Un parcours patient complet'))]
    p.rect(64,224,1152,54,C['teal'],C['teal'],10)
    for i,h in enumerate(headings):p.text(85+i*388,237,345,29,h,22,C['ivory'],bold=True)
    for row,values in enumerate(rows):
        y=294+row*98;p.rect(64,y,1152,84,C['white'] if row%2==0 else 'E8EDE5',radius=10)
        for col,value in enumerate(values):p.text(85+col*388,y+17,345,60,value,23)

    p=page('solution','Sahha connects management, care and collaboration','Sahha relie la gestion, les soins et la collaboration',1,
        'Sahha follows one continuous patient journey. Reception registers the patient and organises the visit. The doctor records and finalises the consultation. Collaboration then shares only the selected information with the intended colleague. The patient has a personal portal for finding a doctor, requesting appointments and following notifications.',
        'Sahha organise un parcours patient continu. Le secrétariat inscrit le patient et prépare la visite. Le médecin renseigne puis finalise la consultation. La collaboration partage ensuite les informations sélectionnées avec le confrère concerné. Le patient dispose de son espace pour rechercher un médecin, demander un rendez-vous et consulter ses notifications.')
    for i,(a,b) in enumerate([(t('Organise','Organiser'),t('Structures, staff, patients\nand appointments','Structures, personnel, patients\net rendez-vous')),(t('Provide care','Soigner'),t('Consultation, diagnosis\nand treatment','Consultation, diagnostic\net traitement')),(t('Collaborate','Collaborer'),t('Messages, referrals\nand controlled sharing','Messages, orientations\net partage maîtrisé'))]):
        p.card(64+i*392,260,368,285,a,b,i==2,size=26)
    p.caption('One identity; separate roles and memberships in each organisation.','Une identité ; des rôles et des affectations propres à chaque structure.')

    p=page('method','An incremental development approach','Une démarche de développement incrémentale',1,
        'I worked in functional increments. For each workflow, I analysed the actors and rules, designed the domain and API contracts, developed the interface and services, then checked their integration. Documentation and version control accompanied each increment. This approach kept implementation aligned with the patient journey.',
        'J’ai travaillé par incréments fonctionnels. Pour chaque parcours, j’ai analysé les acteurs et les règles, conçu le domaine et les contrats API, développé l’interface et les services, puis vérifié leur intégration. La documentation et la gestion de versions accompagnent chaque incrément pour conserver un parcours cohérent.')
    for i,(a,b) in enumerate([(t('Analyse','Analyser'),t('Needs and actors','Besoins et acteurs')),(t('Design','Concevoir'),t('Models and contracts','Modèles et contrats')),(t('Develop','Développer'),t('Interface and services','Interface et services')),(t('Integrate','Intégrer'),t('Tests and delivery','Tests et livraison'))]):
        x=64+i*294;p.card(x,288,270,230,a,b,i==3,size=24)
        if i<3:p.line(x+270,402,x+294,402,arrow=True)

    p=page('actors','Five roles, clearly defined responsibilities','Cinq rôles, des responsabilités claires',2,
        'The platform administrator creates healthcare organisations. The organisation administrator manages departments and staff. Reception handles patient registration and appointments. Doctors manage clinical care and collaboration. Patients use their personal portal. Organisation membership determines where a person can act, and clinical authority is evaluated separately from administrative responsibility.',
        'L’administrateur plateforme crée les structures de santé. L’administrateur de structure gère les services et le personnel. Le secrétariat s’occupe des patients administratifs et des rendez-vous. Les médecins assurent les soins et la collaboration. Le patient utilise son espace personnel. Les droits dépendent du rôle, de la structure et de la ressource concernée.')
    rows=[(t('Platform administrator','Administrateur plateforme'),t('Create and manage organisations','Créer et gérer les structures')),(t('Organisation administrator','Administrateur de structure'),t('Departments, staff and memberships','Services, personnel et affectations')),(t('Receptionist','Secrétaire'),t('Patient registration, appointments and check-in','Inscription, rendez-vous et accueil')),(t('Doctor','Médecin'),t('Availability, clinical care and collaboration','Disponibilités, soins et collaboration')),(t('Patient','Patient'),t('Profile, doctor search, visits and notifications','Profil, recherche, rendez-vous et notifications'))]
    for i,(a,b) in enumerate(rows):
        y=218+i*78;p.rect(64,y,1152,68,radius=10)
        p.text(85,y+14,383,45,a,23,serif=True)
        p.text(485,y+17,701,42,b,23,C['muted'])

    p=page('functional','Functional requirements along the patient journey','Les besoins fonctionnels du parcours patient',2,
        'The functional scope forms three connected groups. Management covers authentication, staff, patient registration and appointments. Care covers consultation, diagnosis, treatment and finalisation. Collaboration covers messages, referrals, consent and revocation. Personal appointments and notifications give the patient visibility into their own journey.',
        'Le périmètre fonctionnel se répartit en trois ensembles reliés. La gestion couvre l’authentification, le personnel, les patients et les rendez-vous. Les soins couvrent la consultation, le diagnostic, le traitement et la finalisation. La collaboration couvre les messages, les orientations, le consentement et la révocation. Le patient suit son propre parcours.')
    for i,(a,b) in enumerate([(t('Manage and schedule','Gérer et planifier'),t('Authentication and organisations\nStaff and patient registration\nAvailability and appointments','Authentification et structures\nPersonnel et inscription\nDisponibilités et rendez-vous')),(t('Record care','Documenter les soins'),t('Consultation and diagnosis\nTreatment and documents\nFinalisation and corrections','Consultation et diagnostic\nTraitement et documents\nFinalisation et corrections')),(t('Communicate and follow up','Communiquer et suivre'),t('Doctor messages and referrals\nConsent and access revocation\nPatient portal and notifications','Messages et orientations\nConsentement et révocation\nEspace patient et notifications'))]):
        p.card(64+i*392,244,368,348,a,b,i==2,size=24)

    p=page('quality','Non-functional requirements','Les besoins non fonctionnels',2,
        'Four qualities guide the solution. Confidentiality requires server-side role, organisation and resource checks. Integrity requires immutable finalised records and attributable corrections. Reliability requires transactions and controlled appointment transitions. Maintainability requires clear service responsibilities and a consistent interface across devices.',
        'Quatre qualités guident la solution. La confidentialité repose sur les contrôles serveur par rôle, structure et ressource. L’intégrité protège les dossiers finalisés et attribue les corrections. La fiabilité repose sur les transactions et les transitions de rendez-vous. La maintenabilité repose sur les responsabilités des services et une interface cohérente.')
    cards=[(t('Confidentiality','Confidentialité'),t('Access by role, organisation and resource','Accès par rôle, structure et ressource')),(t('Integrity','Intégrité'),t('Signed records and attributable corrections','Dossiers signés et corrections attribuées')),(t('Reliability','Fiabilité'),t('Transactions and consistent visit states','Transactions et états métier cohérents')),(t('Maintainability','Maintenabilité'),t('Independent services and a consistent UI','Services indépendants et interface cohérente'))]
    for i,(a,b) in enumerate(cards):p.card(64+(i%2)*588,220+(i//2)*205,564,185,a,b,i==3,size=23)

    p=page('technology','Technology choices and their purpose','Les choix technologiques et leur intérêt',3,
        'React and TypeScript provide reusable interfaces and typed contracts. Java 21 and Spring Boot structure the business APIs. PostgreSQL and Flyway provide transactional data and versioned schemas. Kafka decouples domain events; Redis supports selected session and communication needs. SeaweedFS stores private files. Azure DevOps, Nginx and Azure support automated delivery and HTTPS access.',
        'React et TypeScript apportent des interfaces réutilisables et des contrats typés. Java 21 et Spring Boot structurent les API métier. PostgreSQL et Flyway assurent les transactions et le versionnement des schémas. Kafka découple les événements et Redis répond à des besoins ciblés. SeaweedFS stocke les fichiers privés. Azure DevOps, Nginx et Azure assurent la livraison et l’accès HTTPS.')
    rows=[('React · TypeScript',t('Reusable interfaces and typed API contracts','Interfaces réutilisables et contrats API typés')),('Java 21 · Spring Boot',t('Business APIs, validation and security','API métier, validation et sécurité')),('PostgreSQL · Flyway',t('Transactions and versioned database schemas','Transactions et schémas versionnés')),('Kafka · Redis',t('Domain events and selected session needs','Événements métier et besoins de session ciblés')),('SeaweedFS',t('Private medical-object storage','Stockage privé des documents médicaux')),('Azure DevOps · Nginx · Azure',t('Build, deployment and HTTPS access','Compilation, déploiement et accès HTTPS'))]
    for i,(a,b) in enumerate(rows):
        y=210+i*68;p.rect(64,y,1152,58,C['white'] if i%2==0 else 'E8EDE5',radius=8)
        p.text(83,y+14,464,32,a,22,bold=True);p.text(566,y+14,627,32,b,22,C['muted'])

    p=page('usecases','Use cases: administration and appointments','Cas d’utilisation : gestion et rendez-vous',4,
        'This use-case diagram separates platform administration, organisation administration and reception. The platform administrator creates the organisation. The organisation administrator configures departments and staff roles. Reception registers the patient, books the appointment and records check-in. These are related stages of the same patient journey, with a different responsibility at each stage.',
        'Ce diagramme distingue l’administration de la plateforme, celle de la structure et le secrétariat. La plateforme crée la structure. L’administrateur de structure configure les services et les rôles. Le secrétariat inscrit le patient, planifie le rendez-vous et enregistre l’arrivée. Chaque étape du même parcours correspond à une responsabilité précise.')
    p.rect(242,205,796,410,'EAF0E8',C['line'],10)
    p.text(266,215,720,24,t('SAHHA · Administrative functions','SAHHA · Fonctions administratives'),17,bold=True)
    p.actor(118,258,t('Platform\nadministrator','Administrateur\nplateforme'))
    p.actor(118,462,t('Organisation\nadministrator','Administrateur\nde structure'))
    p.actor(1155,361,t('Receptionist','Secrétaire'))
    labels=[t('Create an organisation','Créer une structure'),t('Manage departments','Gérer les services'),t('Assign staff and roles','Affecter le personnel'),t('Register a patient','Inscrire un patient'),t('Book an appointment','Planifier un rendez-vous'),t('Record check-in','Enregistrer l’arrivée')]
    for i,label in enumerate(labels):p.usecase(284 if i<3 else 674,257+(i%3)*112,318,label)
    for yy in [292]:p.line(140,yy,284,292)
    for yy in [404,516]:p.line(142,497,284,yy)
    for yy in [292,404,516]:p.line(992,yy,1134,397)
    p.caption('Registration includes duplicate checks; booking uses the doctor’s published availability.','L’inscription contrôle les doublons ; la réservation utilise les disponibilités du médecin.')

    p=page('clinical-usecases','Use cases: care, sharing and patient access','Cas d’utilisation : soins, partage et accès patient',4,
        'The doctor records a consultation and can send a scoped referral or revoke access. A referral includes recorded consent. The recipient accepts the referral and reads only the authorised information. The patient consults personal appointments. Messaging and administrative membership are separate from clinical authorisation: neither opens the medical record by itself.',
        'Le médecin renseigne une consultation, transmet une orientation ciblée et peut révoquer l’accès. L’orientation inclut un consentement enregistré. Le destinataire accepte puis consulte uniquement les informations autorisées. Le patient consulte ses rendez-vous personnels. La messagerie et les responsabilités administratives ne donnent aucun accès implicite au dossier clinique.')
    p.rect(242,205,796,410,'EAF0E8',C['line'],10)
    p.text(266,215,720,24,t('SAHHA · Clinical and personal functions','SAHHA · Fonctions cliniques et personnelles'),17,bold=True)
    p.actor(118,352,t('Doctor','Médecin'))
    p.actor(1155,245,t('Patient','Patient'))
    p.actor(1155,466,t('Recipient\ndoctor','Médecin\ndestinataire'))
    for x,y,label in [(284,257,t('Record and finalise care','Renseigner et finaliser')),(284,369,t('Send a scoped referral','Envoyer une orientation')),(284,481,t('Revoke access','Révoquer l’accès')),(674,257,t('View own appointments','Consulter ses rendez-vous')),(674,369,t('Record consent','Enregistrer le consentement')),(674,481,t('Accept and read selection','Accepter et lire la sélection'))]:p.usecase(x,y,318,label)
    for yy in [292,404,516]:p.line(140,388,284,yy)
    p.line(992,292,1135,281);p.line(992,516,1135,502)
    p.line(602,404,674,404,arrow=True,dashed=True)
    p.text(594,367,90,28,'«include»',15,center=True)
    p.caption('A private message supplies context; a separate, explicit grant authorises clinical access.','Un message donne du contexte ; une autorisation explicite distincte ouvre l’accès clinique.')

    p=page('architecture','Application architecture','Architecture de l’application',4,
        'The React browser interface uses HTTPS through Nginx and a single API Gateway. Behind that entry point, eight business services follow domain responsibilities. Each service owns its PostgreSQL data. Kafka carries domain events and SeaweedFS stores document bytes behind the File Service. Eureka, Config Server and Redis provide shared infrastructure without exposing internal components to the browser.',
        'L’interface React utilise HTTPS via Nginx et une passerelle API unique. Huit services métier organisent ensuite les responsabilités par domaine. Chaque service possède ses données PostgreSQL. Kafka transporte les événements et SeaweedFS stocke les documents derrière le service de fichiers. Eureka, Config Server et Redis assurent les fonctions d’infrastructure.')
    p.card(64,206,252,104,'React · TypeScript',t('Browser interface','Interface navigateur'),size=20)
    p.card(385,206,409,104,'Nginx + API Gateway','HTTPS · REST · WebSocket',True,size=20)
    p.card(863,206,353,104,'Eureka · Config · Redis',t('Shared infrastructure','Infrastructure partagée'),size=19)
    p.line(316,258,385,258,arrow=True)
    p.line(794,258,863,258,dashed=True)
    p.line(590,310,590,355,arrow=True)
    p.rect(64,355,1152,162,'EAF0E8',C['line'],12)
    names=[['Auth','Organisation'],['Patient','Scheduling'],['Clinical','File'],['Communication','Notification']]
    for col,pair in enumerate(names):
        for row,label in enumerate(pair):
            x=83+col*284;y=371+row*68;p.rect(x,y,263,53)
            p.text(x+10,y+13,243,30,label,23,center=True)
    for x,xx in [(266,266),(646,667),(1049,1049)]:p.line(x,517,xx,554,arrow=True)
    p.card(64,554,405,99,'PostgreSQL + Flyway',t('Independent service databases','Bases indépendantes par service'),size=20)
    p.card(498,554,338,99,'Kafka',t('Business events','Événements métier'),size=20)
    p.card(865,554,351,99,'SeaweedFS',t('Private files via File Service','Fichiers privés via File Service'),size=20)

    p=page('deployment','Deployment and automated delivery','Déploiement et livraison automatisée',4,
        'Source changes are built and tested in Azure DevOps. The pipeline packages the Java services and React build into a release artifact, then deploys that release to the Azure virtual machine. Nginx serves the interface and forwards API requests through HTTPS. Systemd runs the services; databases, messaging and storage remain internal to the machine.',
        'Azure DevOps compile et teste le code. Le pipeline regroupe les services Java et le build React dans un artefact de livraison, puis déploie cette version sur la machine virtuelle Azure. Nginx sert l’interface et transmet les requêtes API en HTTPS. Systemd exécute les services ; les données, les événements et le stockage restent internes à la machine.')
    for i,(head,body) in enumerate([('GitHub',t('Source code','Code source')),('Azure DevOps',t('Build and tests','Compilation et tests')),(t('Release artifact','Artefact de livraison'),'JARs + React'),('Azure VM',t('Deploy the release','Déployer la version'))]):
        x=64+i*294;p.card(x,222,270,125,head,body,i==3,size=21)
        if i<3:p.line(x+270,282,x+294,282,arrow=True)
    p.rect(64,391,1152,226,'EAF0E8',C['line'],16)
    p.text(89,410,1094,34,t('Microsoft Azure · Ubuntu virtual machine','Microsoft Azure · Machine virtuelle Ubuntu'),25,bold=True)
    boxes=[('Nginx · HTTPS',t('React + API Gateway','React + API Gateway')),('Java 21 · systemd',t('12 application services','12 services applicatifs')),('PostgreSQL · Kafka',t('Redis · SeaweedFS','Redis · SeaweedFS'))]
    for i,(head,body) in enumerate(boxes):
        x=89+i*377;p.card(x,468,352,125,head,body,i==0,size=22)
    p.caption('A public HTTPS entry point; internal services and data stay on loopback.','Un point d’entrée HTTPS public ; les services et les données restent sur l’interface locale.')

    p=page('model','Domain model: patient care and scoped sharing','Modèle métier : soins et partage ciblé',4,
        'The domain model links a patient registration to appointments, then a consultation to its diagnoses. A consultation belongs to one appointment and can contain several diagnoses. A referral identifies the sender, recipient, consent and selected resources. Organisation identifiers scope each reference. These are logical links between domains; the services do not share a physical database.',
        'Le modèle relie une inscription patient aux rendez-vous, puis une consultation à ses diagnostics. Une consultation correspond à un rendez-vous et contient plusieurs diagnostics. Une orientation précise l’émetteur, le destinataire, le consentement et les ressources sélectionnées. Les identifiants de structure délimitent ces liens logiques entre bases indépendantes.')
    titles=[t('Patient registration','Inscription patient'),t('Appointment','Rendez-vous'),t('Consultation','Consultation'),t('Organisation','Structure'),t('Referral','Orientation'),t('Diagnosis','Diagnostic')]
    fields=[t('id · organisationId\nidentity · account link','id · organisationId\nidentité · compte lié'),t('id · patientRegistrationId\ndoctorUserId · status','id · patientRegistrationId\ndoctorUserId · état'),t('id · appointmentId\nstatus · finalizedAt','id · appointmentId\nétat · finalizedAt'),t('id · name\nmemberships · roles','id · nom\naffectations · rôles'),t('sender · recipient\nconsent · scope · expiry','émetteur · destinataire\nconsentement · portée · fin'),t('id · consultationId\nlabel · author','id · consultationId\nlibellé · auteur')]
    for i,(a,b) in enumerate(zip(titles,fields)):p.entity(64+(i%3)*404,234+(i//3)*229,344,a,b)
    for x,x2 in [(408,468),(812,872)]:p.line(x,294,x2,294)
    for x,value in [(414,'1    0..*'),(815,'1    0..1')]:p.text(x-12,261,84,24,value,15,center=True)
    p.line(1044,354,1044,463);p.text(1061,393,130,27,'1 → 0..*',17)
    p.line(812,523,872,523,arrow=True,dashed=True)
    p.text(750,596,448,26,t('A referral selects existing resources.','Une orientation sélectionne des ressources existantes.'),16,C['muted'])
    p.line(236,463,236,354,dashed=True)
    p.caption('Logical references between service-owned data; every patient record is organisation-scoped.','Références logiques entre données propres aux services ; chaque dossier est lié à une structure.')

    p=page('design','Sequence: authorise, share, then revoke','Séquence : autoriser, partager puis révoquer',4,
        'The sending doctor selects the information and records consent. Communication creates the referral, and the recipient accepts it. When that doctor opens a selected resource, Clinical checks the active grant before returning data. After revocation, a new protected read is refused. Kafka publishes the domain events for notifications; each access decision remains with the owning service.',
        'Le médecin émetteur sélectionne les informations et enregistre le consentement. Communication crée l’orientation, que le destinataire accepte. Lors de la lecture, Clinical contrôle l’autorisation active avant de retourner la ressource. Après révocation, une nouvelle lecture est refusée. Kafka diffuse les événements pour les notifications ; le service propriétaire conserve la décision d’accès.')
    xs=[142,462,782,1102]
    heads=[t('Doctor A','Médecin A'),'Communication',t('Doctor B','Médecin B'),'Clinical']
    for x,h in zip(xs,heads):
        p.rect(x-100,212,200,50,C['teal'],C['teal'],9);p.text(x-91,224,182,28,h,21,C['ivory'],center=True)
        p.line(x,262,x,610,dashed=True,color=C['line'])
    messages=[(0,1,305,t('1. Scope + consent','1. Portée + consentement')),(2,1,367,t('2. Accept referral','2. Accepter l’orientation')),(2,3,429,t('3. Open selected data','3. Ouvrir la sélection')),(3,1,483,t('4. Check active grant','4. Contrôler le droit actif')),(0,1,545,t('5. Revoke the grant','5. Révoquer le droit')),(3,2,600,t('6. Refuse a new read','6. Refuser une nouvelle lecture'))]
    for a,b,y,label in messages:
        p.line(xs[a],y,xs[b],y,arrow=True)
        p.text(min(xs[a],xs[b])+12,y-29,abs(xs[a]-xs[b])-24,27,label,19,center=True)
    p.caption('Consent, recipient, selected resources and expiry define the access boundary.','Consentement, destinataire, ressources sélectionnées et expiration délimitent l’accès.')

    chapters={c['id']:c for c in RECEIPT['chapters']}
    role_images={x['role']:x['file'] for x in RECEIPT['roleScreenshots']}
    p=page('features-admin','Manage the organisation and its team','Gérer la structure et son équipe',5,
        'These screens show the platform and organisation administrator workspaces. The platform view presents the healthcare organisations. Inside an organisation, the administrator manages staff memberships and roles. This separation lets one identity work in several organisations while keeping each team and responsibility within its own structure.',
        'Ces écrans présentent les espaces de la plateforme et de l’administrateur de structure. La plateforme affiche les structures de santé. Dans une structure, l’administrateur gère les affectations et les rôles du personnel. Une même identité peut ainsi travailler dans plusieurs structures avec des responsabilités propres à chacune.')
    p.screenshot(64,220,560,315,role_images['Platform-Administrator'])
    p.screenshot(650,220,566,318.375,chapters['UC-01']['screenshot'])
    p.text(64,558,560,52,t('Platform · healthcare organisations','Plateforme · structures de santé'),24,serif=True)
    p.text(650,558,566,52,t('Organisation · staff and roles','Structure · personnel et rôles'),24,serif=True)

    p=page('features-care','From reception to the clinical record','De l’accueil au dossier clinique',5,
        'Reception follows appointment states and the waiting list. The doctor then works in the clinical record, documenting the assessment and care plan. Finalisation locks the signed source, while corrections are recorded separately with their author and reason. The interface reflects the different responsibilities of reception and clinical care.',
        'Le secrétariat suit l’état des rendez-vous et la liste d’attente. Le médecin renseigne ensuite l’évaluation et le plan de soins dans le dossier clinique. La finalisation verrouille la source signée ; les corrections sont enregistrées séparément avec leur auteur et leur motif. Les écrans reflètent ces responsabilités distinctes.')
    p.screenshot(64,220,560,315,chapters['UC-02']['screenshot'])
    p.screenshot(650,220,566,370,chapters['UC-03']['screenshot'],(400,178,920,832))
    p.text(64,558,560,54,t('Reception · visits and waiting list','Secrétariat · visites et liste d’attente'),24,serif=True)
    p.text(650,605,566,29,t('Doctor · structured clinical record','Médecin · dossier clinique structuré'),23,serif=True)

    p=page('features-sharing','Share only the information a colleague needs','Partager uniquement les informations utiles',5,
        'This referral requests a second opinion about one selected diagnosis. The screen identifies the sender, recipient, purpose and recorded consent. The recipient opens that selection without gaining the full record. Revoking the same referral removes that access. This controlled collaboration is the main distinction of Sahha.',
        'Cette orientation demande un second avis sur un diagnostic sélectionné. L’écran précise l’émetteur, le destinataire, l’objectif et le consentement enregistré. Le destinataire ouvre cette sélection sans recevoir l’ensemble du dossier. La révocation du même partage retire cet accès. Cette collaboration maîtrisée constitue la particularité de Sahha.')
    p.screenshot(64,205,820,461.25,chapters['UC-06']['screenshot'])
    p.card(915,223,301,390,t('A defined scope','Une portée définie'),t('Named recipient\n\nRecorded consent\n\nSelected resources\n\nRevocable access','Destinataire identifié\n\nConsentement enregistré\n\nRessources sélectionnées\n\nAccès révocable'),True,size=23)

    p=page('features-patient','A personal space for the patient','Un espace personnel pour le patient',5,
        'The patient links their account to their own registration. They can then find a doctor, review availability and request an appointment. The history displays the actual visit status, and the notification inbox provides personal updates. The portal presents patient-facing information rather than professional clinical controls.',
        'Le patient associe son compte à sa propre inscription. Il peut rechercher un médecin, consulter les disponibilités et demander un rendez-vous. L’historique affiche l’état réel des visites et la boîte de notifications regroupe les informations personnelles. Cet espace présente les fonctions adaptées au patient.')
    p.screenshot(64,220,820,435,chapters['UC-08']['screenshot'],(0,160,1920,1000))
    p.card(914,228,302,365,t('Patient self-service','Autonomie du patient'),t('Personal profile\n\nDoctor search\n\nAppointment requests\n\nNotifications','Profil personnel\n\nTrouver un médecin\n\nRendez-vous\n\nNotifications'),True,size=23)

    p=page('demo','The patient journey in two minutes','Le parcours patient en deux minutes',5,
        'The video follows the same application journey: organisation and staff, appointment and check-in, clinical record, messaging, selected sharing, revocation and the patient portal. The actors change, while the patient context remains consistent. Click the image to play the two-minute recording.',
        'La vidéo suit le parcours dans l’application : structure et personnel, rendez-vous et arrivée, dossier clinique, messagerie, partage ciblé, révocation et espace patient. Les acteurs changent tout en conservant le même contexte patient. Cliquer sur l’image pour lancer la démonstration de deux minutes.')
    p.screenshot(160,200,960,416,chapters['UC-02']['screenshot'],(0,160,1920,832))
    p.extra.append(f'<circle cx="640" cy="408" r="49" fill="#{C["teal"]}" opacity=".95"/><polygon points="626,382 626,434 666,408" fill="#{C["ivory"]}"/>')
    p.caption('Click to play · 2 minutes · synthetic demonstration data','Cliquer pour lire · 2 minutes · données de démonstration fictives')

    p=page('results','A connected, deployed healthcare platform','Une plateforme de santé intégrée et déployée',6,
        'The internship delivered role-specific interfaces, persistent business services and a coherent patient journey. Appointment management connects to clinical care, while collaboration uses explicit access rules. The application is deployed on Azure with HTTPS access and an automated delivery pipeline. Five role types and eight workflows are represented in the demonstration.',
        'Le stage a produit des interfaces adaptées aux rôles, des services métier persistants et un parcours patient cohérent. Les rendez-vous sont reliés aux soins et la collaboration repose sur des droits explicites. L’application est déployée sur Azure avec un accès HTTPS et une chaîne de livraison automatisée. La démonstration couvre cinq types d’utilisateurs et huit parcours.')
    for i,(a,b) in enumerate([(t('Integrated workflows','Parcours intégrés'),t('Five roles\nEight demonstrated workflows','Cinq rôles\nHuit parcours démontrés')),(t('Controlled collaboration','Collaboration maîtrisée'),t('Selected sharing\nConsent and revocation','Partage ciblé\nConsentement et révocation')),(t('Cloud delivery','Livraison cloud'),t('Application on Azure\nHTTPS and CI/CD','Application sur Azure\nHTTPS et CI/CD'))]):p.card(64+i*392,265,368,285,a,b,i==2,size=26)

    p=page('skills','Skills developed during the internship','Les compétences acquises durant le stage',6,
        'The project strengthened my requirements analysis and domain modelling. I developed full-stack integration across interfaces, APIs, databases and events. I also gained practical experience with access control, integration tests, diagnosis and Azure delivery. Working through functional increments improved my autonomy and technical communication.',
        'Le projet a renforcé mes compétences en analyse des besoins et modélisation métier. J’ai développé l’intégration full-stack entre interfaces, API, bases de données et événements. J’ai également progressé en contrôle d’accès, tests d’intégration, diagnostic et livraison Azure. Le travail par incréments a développé mon autonomie et ma communication technique.')
    for i,(a,b) in enumerate([(t('Analyse and design','Analyser et concevoir'),t('Requirements · UML\nDomain and API modelling','Besoins · UML\nModélisation métier et API')),(t('Develop and integrate','Développer et intégrer'),t('React · Spring Boot\nTransactions and events','React · Spring Boot\nTransactions et événements')),(t('Deliver and communicate','Livrer et communiquer'),t('CI/CD · Azure\nDocumentation and autonomy','CI/CD · Azure\nDocumentation et autonomie'))]):p.card(64+i*392,265,368,285,a,b,i==2,size=26)

    p=page('future','Perspectives for the next product stage','Les perspectives d’évolution du produit',6,
        'Future development can extend the platform through external healthcare integrations, broader business modules and a richer patient experience. Priorities can be selected from user feedback while retaining the same domain boundaries and access principles. Examples include laboratory and radiology integrations, billing and a mobile patient application.',
        'La plateforme peut évoluer vers des intégrations de santé externes, de nouveaux modules métier et une expérience patient enrichie. Les priorités peuvent être choisies à partir des retours utilisateurs en conservant les mêmes domaines et principes d’accès. Les pistes comprennent les laboratoires, la radiologie, la facturation et une application mobile patient.')
    for i,(a,b) in enumerate([(t('Healthcare integrations','Intégrations de santé'),t('Laboratory and radiology\nExternal interoperability','Laboratoire et radiologie\nInteropérabilité externe')),(t('Business extensions','Extensions métier'),t('Billing\nAdditional organisation tools','Facturation\nNouveaux outils de gestion')),(t('Patient experience','Expérience patient'),t('Mobile application\nPersonal follow-up','Application mobile\nSuivi personnalisé'))]):p.card(64+i*392,265,368,285,a,b,i==2,size=26)

    p=page('closing','Thank you','Merci',6,'Thank you for your attention. I am ready for your questions.','Merci pour votre attention. Je suis à votre disposition pour vos questions.',True)
    p.text(64,220,920,130,t('Thank you.','Merci.'),100,serif=True)
    p.text(68,389,850,58,t('Questions and discussion','Questions et échanges'),34,C['mint'])
    p.text(68,531,1000,40,'Mohamed Fares Jebali · Peregrine IT · ESPRIT',22,C['ivory'])
    theme.constellation(p.scene,1060,367,.70)
    assert len(pages)==len(TIMES)==25 and pages[-1].key=='closing'
    forbidden=re.compile(r'\bpending\b|still to|awaiting|to validate|à valider|à vérifier|en attente|reste à|restent à',re.I)
    for page in pages:
        assert not forbidden.search(' '.join(page.texts+[page.notes])),page.key
    return pages


def prepare():
    WORK.mkdir(parents=True,exist_ok=True)
    for language in ('en','fr'):
        pages=build(language)
        directory=WORK/language;(directory/'slides').mkdir(parents=True,exist_ok=True)
        entries=[]
        svgs=[]
        for i,page in enumerate(pages,1):
            svg=page.svg(i,len(pages));(directory/'slides'/f'{i:02}.svg').write_text(svg,encoding='utf-8')
            svgs.append(f'<section class="slide" data-index="{i}" aria-label="{escape(page.title,quote=True)}">{svg}</section>')
            entries.append({'page':i,'key':page.key,'title':page.title,'section':page.section,'seconds':TIMES[i-1],'text':page.texts,'notes':page.notes,'textBoxes':page.boxes})
        title=tr(language,'Sahha — Engineering Internship','Sahha — Stage Ingénieur')
        html='''<!doctype html><html lang="LANG"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>TITLE</title><style>
*{box-sizing:border-box}body{margin:0;background:#142f35;font-family:Arial}.slide{width:1280px;height:720px;background:#f5f3eb;margin:24px auto;position:relative}.slide svg{display:block}body.presenting{overflow:hidden}.presenting .slide{display:none;margin:0;position:absolute;left:50%;top:50%;transform:translate(-50%,-50%) scale(var(--scale,1))}.presenting .slide.active{display:block}.controls{position:fixed;bottom:8px;right:12px;display:flex;gap:6px;z-index:9}button{background:#142f35;color:#f5f3eb;border:1px solid #9cc6a7;padding:9px 12px;border-radius:6px;cursor:pointer}dialog{border:0;background:#142f35;padding:12px;width:min(1200px,96vw)}dialog::backdrop{background:#000d}video{width:100%;display:block}dialog button{float:right;margin-bottom:8px}
@page{size:1280px 720px;margin:0}@media print{body{background:white}.slide,.presenting .slide{display:block!important;position:relative!important;left:auto!important;top:auto!important;transform:none!important;margin:0!important;break-after:page}.slide:last-of-type{break-after:auto}.controls,dialog{display:none!important}}
</style><body>SLIDES<div class="controls"><button onclick="start()">PRESENT</button><button onclick="go(-1)">←</button><button onclick="go(1)">→</button></div><dialog id="player"><button onclick="stopVideo()">×</button><video controls preload="metadata" src="media/Sahha-Demo-LANGUP.mp4"></video></dialog><script>
let index=0;const slides=[...document.querySelectorAll('.slide')];function fit(){document.documentElement.style.setProperty('--scale',Math.min(innerWidth/1280,innerHeight/720))}function show(){slides.forEach((s,i)=>s.classList.toggle('active',i===index))}function go(n){index=Math.max(0,Math.min(slides.length-1,index+n));show()}function start(){document.body.classList.add('presenting');show();fit()}function stopVideo(){document.querySelector('video').pause();document.getElementById('player').close()}function play(){const d=document.getElementById('player');d.showModal();document.querySelector('video').play()}slides[20].addEventListener('click',play);addEventListener('resize',fit);addEventListener('keydown',e=>{if(document.getElementById('player').open)return;if(['ArrowRight','PageDown',' '].includes(e.key)){e.preventDefault();start();go(1)}if(['ArrowLeft','PageUp'].includes(e.key)){e.preventDefault();start();go(-1)}if(e.key==='Escape')document.body.classList.remove('presenting')});show();fit();</script></body></html>'''
        html=html.replace('LANGUP',language.upper()).replace('LANG',language).replace('TITLE',escape(title)).replace('SLIDES',''.join(svgs))
        (directory/'Sahha.html').write_text(html,encoding='utf-8')
        (directory/'content.json').write_text(json.dumps(entries,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(f'Prepared 25 visible slides per language; {sum(TIMES)} seconds including video; closing is last.',flush=True)


def run(args, timeout=180):
    result=subprocess.run(args,capture_output=True,timeout=timeout)
    if result.returncode:raise RuntimeError('Local media tool failed: '+result.stderr.decode('utf-8','replace')[-1400:])
    return result.stdout


def videos():
    directory=WORK/'edited-video';directory.mkdir(exist_ok=True)
    OUT.mkdir(parents=True,exist_ok=True);(OUT/'media').mkdir(exist_ok=True)
    chapters={c['id']:c for c in RECEIPT['chapters']}
    labels={
        'UC-01':('Organisation and staff','Structure et personnel'),
        'UC-02':('Appointment booking and patient check-in','Prise de rendez-vous et accueil du patient'),
        'UC-03':('Structured consultation and signed clinical record','Consultation structurée et dossier clinique signé'),
        'UC-05':('A private conversation between doctors','Une conversation privée entre médecins'),
        'UC-06':('Consent and access to selected information','Consentement et accès aux informations sélectionnées'),
        'UC-07':('Revoke the grant and control access','Révoquer le partage et contrôler l’accès'),
        'UC-08':('The patient’s appointments and personal space','Les rendez-vous et l’espace personnel du patient')}
    def edit(job):
        language,key,seconds=job;c=chapters[key]
        textfile=directory/f'{language}-{key}.txt';textfile.write_text(tr(language,*labels[key]),encoding='utf-8')
        tf=str(textfile).replace('\\','/').replace(':','\\:')
        crop='crop=1320:744:0:170,scale=1920:1080,' if key=='UC-03' else 'crop=1020:574:890:430,scale=1920:1080,' if key=='UC-05' else ''
        vf=crop+f'setpts={seconds/c["videoInfo"]["durationSeconds"]:.9f}*PTS,fps=25,tpad=stop_mode=clone:stop_duration=2,trim=duration={seconds},drawbox=x=0:y=ih-86:w=iw:h=86:color=black@0.74:t=fill,'+f"drawtext=fontfile='C\\:/Windows/Fonts/arial.ttf':textfile='{tf}':fontcolor=white:fontsize=28:x=32:y=1022"
        target=directory/f'{language}-{key}.mp4'
        run(['ffmpeg','-hide_banner','-loglevel','error','-nostdin','-y','-i',str(CAPTURE/c['video']),'-vf',vf,'-an','-c:v','libx264','-threads','2','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',str(target)])
        frame=run(['ffmpeg','-hide_banner','-loglevel','error','-nostdin','-i',str(target),'-frames:v','1','-f','image2pipe','-vcodec','png','-'])
        image=Image.open(io.BytesIO(frame)).convert('RGB')
        assert sum(1 for pixel in image.crop((0,1018,1800,1070)).getdata() if min(pixel)>210)>500,(language,key,'Caption is not visible')
        print('Edited:',language,key,flush=True)
        return target
    jobs=[(language,key,seconds) for language in ('en','fr') for key,seconds in VIDEO_BUDGET]
    with ThreadPoolExecutor(max_workers=2) as pool:list(pool.map(edit,jobs))
    for language in ('en','fr'):
        listing=directory/f'{language}-concat.txt'
        listing.write_text(''.join("file '"+str(directory/f'{language}-{key}.mp4').replace('\\','/')+"'\n" for key,_ in VIDEO_BUDGET),encoding='utf-8')
        target=OUT/'media'/f'Sahha-Demo-{language.upper()}.mp4'
        run(['ffmpeg','-hide_banner','-loglevel','error','-nostdin','-y','-f','concat','-safe','0','-i',str(listing),'-c','copy','-movflags','+faststart',str(target)])
        info=json.loads(run(['ffprobe','-v','error','-show_entries','format=duration','-of','json',str(target)]))
        assert abs(float(info['format']['duration'])-120)<.05
        run(['ffmpeg','-hide_banner','-loglevel','error','-xerror','-nostdin','-threads','2','-i',str(target),'-an','-f','null','-'])
    print('Two 120-second EN/FR edits fully decoded. Original footage and receipts retained.',flush=True)


def video_link(pptx, language):
    with ZipFile(pptx) as z:parts={n:z.read(n) for n in z.namelist()}
    path='ppt/slides/slide21.xml';s=parts[path].decode('utf-8')
    old='<p:cNvPr id="2" name="Slide appearance"/>'
    assert old in s
    s=s.replace(old,'<p:cNvPr id="2" name="Play the two-minute demonstration"><a:hlinkClick r:id="rIdVideo"/></p:cNvPr>')
    parts[path]=s.encode('utf-8')
    relpath='ppt/slides/_rels/slide21.xml.rels';s=parts[relpath].decode('utf-8')
    s=s.replace('</Relationships>',f'<Relationship Id="rIdVideo" Type="{R}/hyperlink" Target="media/Sahha-Demo-{language.upper()}.mp4" TargetMode="External"/></Relationships>')
    assert 'rIdVideo' in s;parts[relpath]=s.encode('utf-8')
    with ZipFile(pptx,'w',ZIP_DEFLATED) as z:
        for name,data in parts.items():z.writestr(name,data)


def validate_pptx(file,language,slides):
    with ZipFile(file) as z:
        assert z.testzip() is None
        names=set(z.namelist())
        for name in names:
            if name.endswith(('.xml','.rels')):ET.fromstring(z.read(name))
            if name.endswith('.rels'):
                base='' if name=='_rels/.rels' else posixpath.dirname(posixpath.dirname(name))
                for rel in ET.fromstring(z.read(name)):
                    if rel.get('TargetMode')=='External':
                        assert (file.parent/rel.get('Target')).is_file();continue
                    resolved=posixpath.normpath(posixpath.join(base,rel.get('Target')))
                    assert resolved in names,(name,resolved)
        p=ET.fromstring(z.read('ppt/presentation.xml'))
        assert len(p.findall('.//{'+P+'}sldId'))==25
        for i,slide in enumerate(slides,1):
            node=ET.fromstring(z.read(f'ppt/slides/slide{i}.xml'))
            assert node.get('show')!='0'
            assert node.find('{'+P+'}cSld').get('name')==slide.title
            assert sha256(z.read(f'ppt/media/slide{i}.png')).hexdigest()==digest(WORK/language/'slides'/f'{i:02}.png')
        assert ET.fromstring(z.read('ppt/slides/slide25.xml')).find('{'+P+'}cSld').get('name')==tr(language,'Thank you','Merci')
    return {'file':file.name,'slides':25,'visibleSlides':25,'closingSlide':25,'imageHashes':'PASS','xmlAndRelationships':'PASS','videoLink':'PASS','sha256':digest(file)}


def package():
    OUT.mkdir(parents=True,exist_ok=True)
    results=[]
    for language in ('en','fr'):
        pages=build(language)
        slides=[SimpleNamespace(name=p.title,bg=p.scene.bg,nodes=[],appendix=False,language='en-US' if language=='en' else 'fr-FR',notes='') for p in pages]
        images=[WORK/language/'slides'/f'{i:02}.png' for i in range(1,26)]
        file=OUT/('Sahha-English.pptx' if language=='en' else 'Sahha-Francais.pptx')
        theme.write_pptx(slides,file,image_paths=images)
        video_link(file,language)
        results.append(validate_pptx(file,language,pages))
        stem='English' if language=='en' else 'Francais'
        shutil.copy2(WORK/language/'Sahha.pdf',OUT/f'Sahha-{stem}.pdf')
        shutil.copy2(WORK/language/'Sahha.html',OUT/f'Sahha-{stem}.html')
        shutil.copy2(WORK/language/'Overview.png',OUT/f'Overview-{stem}.png')
        clock=0;notes=[]
        for i,p in enumerate(pages,1):
            notes.append(f'{i:02d}. {p.title}\n{clock//60:02d}:{clock%60:02d} · {TIMES[i-1]} s\n{p.notes}\n')
            clock+=TIMES[i-1]
        (OUT/f'Speaker-Notes-{stem}.txt').write_text('\n'.join(notes),encoding='utf-8')
    coverage=[]
    indices={p.key:i for i,p in enumerate(build('en'),1)}
    aliases={'architecture':['architecture','deployment'],'design':['design','usecases','clinical-usecases','model'],'features':['features-admin','features-care','features-sharing','features-patient']}
    for identifier,requirement,keys in REQUIREMENTS:
        expanded=set()
        for key in keys:expanded.update(aliases.get(key,[key]))
        expanded.discard('features')
        nums=sorted({indices[k] for k in expanded if k in indices})
        assert nums,identifier
        coverage.append({'id':identifier,'university_requirement_fr':requirement,'pages':nums})
    technical={'status':'BUILT_AND_RENDERED','languages':results,'durationSeconds':sum(TIMES),'videoSeconds':120,'bufferToTenMinutes':600-sum(TIMES),'universityRequirements':coverage,'nativePowerPoint':'Not exercised by this builder','screenshotSource':str(CAPTURE),'footage':'Genuine captures; consultation/message crops focus on their relevant panel; original footage and technical limitations remain unchanged in project evidence.'}
    (WORK/'validation.json').write_text(json.dumps(technical,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    (OUT/'Start-Here.txt').write_text('SAHHA — PRESENTATION / PRÉSENTATION\n\nEnglish: Sahha-English.pptx\nFrançais : Sahha-Francais.pptx\n\nExtract the entire ZIP and keep the media folder beside the presentations.\nOn slide 21, click the image to play the two-minute video.\nPDF versions and browser presentations are also included.\n\nExtraire tout le ZIP et garder le dossier media à côté des présentations.\nSur la diapositive 21, cliquer sur l’image pour lancer la vidéo de deux minutes.\nDes versions PDF et navigateur sont également fournies.\n\n25 slides / diapositives · 9 min 30 s + 30 s margin / marge\nThe thank-you slide is the final slide. / Les remerciements sont à la fin.\n',encoding='utf-8')
    source_files=[p for p in OUT.rglob('*') if p.is_file()]
    archive=OUT.parent/'Sahha-University-EN-FR.zip'
    with ZipFile(archive,'w',ZIP_DEFLATED) as z:
        for source in source_files:z.write(source,source.relative_to(OUT).as_posix(),compress_type=ZIP_STORED if source.suffix=='.mp4' else ZIP_DEFLATED)
    with ZipFile(archive) as z:
        assert z.testzip() is None
        assert not any('credentials' in n.lower() or '.state' in n.lower() for n in z.namelist())
    (WORK/'package.json').write_text(json.dumps({'file':str(archive),'sha256':digest(archive),'files':len(source_files)},indent=2)+'\n')
    print(json.dumps({'status':'PASS','slidesEach':25,'seconds':sum(TIMES),'archive':str(archive),'output':str(OUT)},ensure_ascii=True),flush=True)


if __name__=='__main__':
    {'prepare':prepare,'videos':videos,'package':package}[sys.argv[1]]()
