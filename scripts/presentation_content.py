"""Sahha content mapped to both user-provided internship brief screenshots."""
import build_presentation_theme as theme

C = theme.C
TIMES = [15,20,20,30,25,25,20,25,25,40,35,35,35,120,25,20,20,5]
MAIN = len(TIMES)
REQUIREMENTS = [
    ('INTRO','Présentation générale du projet.',['intro']),
    ('1A','Présentation de l’entreprise d’accueil.',['company']),
    ('1B','Présentation de la problématique.',['problem']),
    ('1C','Étude et critique de l’existant.',['existing']),
    ('1D','Présentation de la solution proposée.',['solution']),
    ('1E','Méthodologie de travail adoptée.',['method']),
    ('2A','Identification des acteurs du système.',['actors']),
    ('2B','Présentation des besoins fonctionnels.',['functional']),
    ('2C','Présentation des besoins non fonctionnels.',['quality']),
    ('3A','Présentation des langages de programmation, frameworks, bases de données et outils utilisés.',['technology']),
    ('3B','Justification des choix technologiques.',['technology']),
    ('4A','Présentation de l’architecture de la solution.',['architecture']),
    ('4B','Présentation des diagrammes de conception pertinents, le cas échéant.',['design','usecases','model']),
    ('5A','Présentation des principales fonctionnalités développées.',['features']),
    ('5B','Démonstration de l’application.',['demo']),
    ('CA','Bilan des travaux réalisés et des résultats obtenus.',['results']),
    ('CB','Compétences acquises durant le stage.',['skills']),
    ('CC','Perspectives d’amélioration et évolutions possibles.',['future'])
]


def clock(value):
    return f'{value//60:02d}:{value%60:02d}'


class Deck:
    def __init__(self, language):
        self.language, self.slides = language, []

    def tr(self, en, fr):
        return en if self.language == 'en' else fr

    def new(self, key, title, section, dark=False):
        s = theme.Slide(self.tr(*title),dark)
        s.key, s.appendix = key,len(self.slides)>=MAIN
        s.language = 'en-US' if self.language=='en' else 'fr-FR'
        s.seconds = TIMES[len(self.slides)] if not s.appendix else 0
        s.label(64,48,self.tr(*section))
        if key not in ('intro','closing'):
            size = 50
            while len(theme.wrap(s.name,1148,size,True))>2:
                size-=2
            s.text(64,99,1152,s.name,size,serif=True,leading=1.12)
        self.slides.append(s)
        return s

    def card(self,s,x,y,w,h,title,body,dark=False,size=24):
        fg,muted=(C['ivory'],C['mint']) if dark else (C['text'],C['muted'])
        s.rect(x,y,w,h,C['teal'] if dark else C['white'],None if dark else C['line'],18)
        heading,pad,gap=(24,16,9) if h<180 else (29,25,21)
        lines=theme.wrap(title,w-60,heading,True)
        s.text(x+28,y+pad,w-56,title,heading,fg,serif=True)
        top=y+pad+len(lines)*heading*1.22+gap
        while top+len(theme.wrap(body,w-60,size))*size*1.3+8>y+h-12 and size>18:
            size-=1
        assert top+len(theme.wrap(body,w-60,size))*size*1.3+8<=y+h-8,(self.language,s.key,title)
        s.text(x+28,top,w-56,body,size,muted,leading=1.3)

    def caption(self,s,en,fr):
        value=self.tr(en,fr)
        size=17
        while len(theme.wrap(value,1136,size))>1 and size>14:
            size-=1
        s.text(68,625,1140,value,size,C['mint'] if s.dark else C['muted'])

    def arrow(self,s,x,y,x2,y2):
        s.line(x,y,x2,y2,C['mint'],2)
        if y==y2:
            direction=1 if x2>x else -1
            s.line(x2-direction*7,y2-5,x2,y2,C['mint'],2)
            s.line(x2-direction*7,y2+5,x2,y2,C['mint'],2)

    def three(self,s,items,y=247,h=340):
        for i,(title,body) in enumerate(items):
            self.card(s,64+i*392,y,368,h,title,body,i==2)

    def table(self,s,headings,rows,widths,y=235,row_height=60,size=22):
        s.rect(64,y,1152,52,C['teal'],radius=12)
        x=84
        for label,width in zip(headings,widths):
            s.text(x,y+14,width-30,label,20,C['ivory'],bold=True)
            x+=width
        for i,row in enumerate(rows):
            top=y+59+i*row_height
            s.rect(64,top,1152,row_height-6,C['white'] if i%2==0 else 'EBF0E8',radius=9)
            x=84
            for value,width in zip(row,widths):
                s.text(x,top+10,width-30,value,size,C['text'] if x==84 else C['muted'],leading=1.14)
                node=s.nodes[-1]
                assert node['y']+node['h']<=top+row_height,(self.language,s.key,value)
                x+=width


def build(language):
    d=Deck(language)
    t=d.tr
    s=d.new('intro',('SAHHA','SAHHA'),('Introduction · Engineering internship','Introduction · Stage ingénieur'),True)
    s.text(60,180,760,'Sahha',116,serif=True)
    s.text(68,345,750,t('Healthcare management\nand medical collaboration.','Gestion des structures de santé\net collaboration médicale.'),35,leading=1.27)
    s.line(68,468,158,468,C['copper'],3)
    s.text(68,510,760,'Mohamed Fares Jebali · Peregrine IT · ESPRIT',20,C['mint'])
    s.text(68,553,760,'15/07/2026 — 15/09/2026',19,C['ivory'])
    theme.constellation(s,1040,350,.8)

    s=d.new('company',('Host company: Peregrine IT','Entreprise d’accueil : Peregrine IT'),('1 · Project context','1 · Cadre du projet'))
    d.card(s,64,242,540,356,t('Custom web applications','Applications web sur mesure'),
           t('A small startup that designs and develops web applications around clients’ functional needs.\n\nLocation: Bekalta, Tunisia.',
             'Une petite startup spécialisée dans la conception et le développement d’applications web adaptées aux besoins de ses clients.\n\nImplantation : Bekalta, Tunisie.'),size=26)
    d.card(s,632,242,584,356,t('My internship assignment','Ma mission de stage'),
           t('Analyse, design and integrate Sahha’s V1 healthcare workflows.\n\nSupervisor: Zouaii Tarek\nDuration: two months',
             'Analyser, concevoir et intégrer les parcours de soins de Sahha V1.\n\nEncadrant : Zouaii Tarek\nDurée : deux mois'),True,26)

    s=d.new('problem',('Problem: coordinate a complete patient journey','Problématique : coordonner le parcours patient'),('1 · Project context','1 · Cadre du projet'))
    s.text(64,258,496,t('How can one platform connect administration, care and collaboration?',
                        'Comment relier la gestion administrative, les soins et la collaboration dans une même plateforme ?'),39,serif=True,leading=1.22)
    for i,(a,b) in enumerate([
        (t('Coordinate activities','Coordonner les activités'),t('Appointments, arrivals and consultations must follow one coherent journey.','Rendez-vous, arrivées et consultations doivent suivre un parcours cohérent.')),
        (t('Share useful information','Partager l’information utile'),t('The right actor needs the right information at the right stage.','Le bon acteur doit disposer de l’information utile au bon moment.')),
        (t('Respect responsibilities','Respecter les responsabilités'),t('Administrative access and clinical access remain distinct.','Les accès administratifs et cliniques restent distincts.'))]):
        d.card(s,620,233+i*126,596,122,a,b,size=21)

    s=d.new('existing',('Existing baseline: strengths and limitations','Étude et critique de l’existant'),('1 · Project context','1 · Cadre du projet'))
    d.table(s,[t('Initial baseline','Base initiale'),t('Critical assessment','Analyse critique'),t('Sahha contribution','Apport de Sahha')],[
        [t('Approved React interface','Interface React approuvée'),t('Consistent visual design and role workspaces.','Design cohérent et espaces par rôle.'),t('Preserve the established interface.','Conserver l’interface existante.')],
        [t('Simulated workflows and data','Parcours et données simulés'),t('Screens alone do not prove persisted operations.','Les écrans seuls ne prouvent pas la persistance.'),t('Connect real APIs and databases.','Relier les API et les bases réelles.')],
        [t('Multi-step user journey','Parcours entre plusieurs étapes'),t('States and permissions must remain consistent.','États et droits doivent rester cohérents.'),t('Implement business rules and integration checks.','Intégrer les règles métier et les contrôles.')]
    ],[340,420,352],row_height=101,size=23)
    d.caption(s,'Baseline examined: the initial React prototype, before integration with business APIs.','Existant étudié : le prototype React initial, avant son intégration aux API métier.')

    s=d.new('solution',('Proposed solution: one connected platform','Solution proposée : une plateforme coordonnée'),('1 · Project context','1 · Cadre du projet'))
    d.three(s,[(t('Manage the organisation','Gérer la structure'),t('Departments, staff roles, patient registration and appointment planning.','Services, rôles du personnel, inscription des patients et planification.')),
               (t('Support patient care','Accompagner les soins'),t('Consultations, diagnoses, treatment and private documents.','Consultations, diagnostics, traitements et documents privés.')),
               (t('Enable collaboration','Permettre la collaboration'),t('Doctor messaging, referrals, scoped sharing and notifications.','Messagerie médicale, orientations, partage limité et notifications.'))])
    d.caption(s,'V1 prioritises an end-to-end journey for practices, clinics and hospitals.','La V1 privilégie un parcours complet pour les cabinets, cliniques et hôpitaux.')

    s=d.new('method',('Working method: incremental delivery','Méthodologie : une démarche incrémentale'),('1 · Project context','1 · Cadre du projet'))
    stages=[(t('Analyse','Analyser'),t('Actors, needs and project scope.','Acteurs, besoins et périmètre.')),
            (t('Design','Concevoir'),t('Domains, diagrams and API contracts.','Domaines, diagrammes et contrats API.')),
            (t('Integrate','Intégrer'),t('Interface, services and persisted data.','Interface, services et données persistées.')),
            (t('Verify','Vérifier'),t('Success, denial and recovery paths.','Parcours de succès, de refus et de reprise.'))]
    for i,(title,body) in enumerate(stages):
        x=64+i*294
        d.card(s,x,269,270,286,title,body,i==3,26)
        if i<3:d.arrow(s,x+270,412,x+294,412)
    d.caption(s,'Each functional slice is integrated, checked and documented before the next.','Chaque tranche fonctionnelle est intégrée, vérifiée et documentée avant la suivante.')

    s=d.new('actors',('Five actors with distinct responsibilities','Cinq acteurs aux responsabilités distinctes'),('2 · Requirements analysis','2 · Analyse des besoins'))
    roles=[(t('Platform administrator','Administrateur plateforme'),t('Create healthcare organisations.','Créer les structures de santé.')),
           (t('Organisation administrator','Administrateur de structure'),t('Manage departments, invitations and memberships.','Gérer les services, les invitations et les affectations.')),
           (t('Receptionist','Secrétaire'),t('Register patients, book visits and record arrivals.','Inscrire les patients, planifier et enregistrer les arrivées.')),
           (t('Doctor','Médecin'),t('Manage availability, care, documents and collaboration.','Gérer les disponibilités, les soins, les documents et la collaboration.')),
           (t('Patient','Patient'),t('Use the personal profile, appointments and notifications.','Utiliser le profil personnel, les rendez-vous et les notifications.'))]
    for i,(role,detail) in enumerate(roles):
        y=239+i*73
        s.rect(64,y,1152,65,C['white'],C['line'],12)
        s.text(84,y+15,343,role,24,serif=True)
        s.text(462,y+14,724,detail,22,C['muted'])

    s=d.new('functional',('Functional requirements','Besoins fonctionnels'),('2 · Requirements analysis','2 · Analyse des besoins'))
    d.three(s,[(t('Organise and schedule','Organiser et planifier'),t('Authenticate and select a structure.\nManage staff and patients.\nOffer availability and book visits.','S’authentifier et choisir une structure.\nGérer le personnel et les patients.\nProposer des créneaux et réserver.')),
               (t('Record patient care','Documenter les soins'),t('Start a consultation.\nRecord diagnosis and treatment.\nFinalise and manage private documents.','Démarrer une consultation.\nSaisir le diagnostic et le traitement.\nFinaliser et gérer les documents privés.')),
               (t('Communicate and follow up','Communiquer et suivre'),t('Exchange doctor messages.\nShare with consent and revoke.\nProvide patient self-service and notifications.','Échanger entre médecins.\nPartager avec consentement et révoquer.\nOffrir le suivi patient et les notifications.'))])

    s=d.new('quality',('Non-functional requirements','Besoins non fonctionnels'),('2 · Requirements analysis','2 · Analyse des besoins'))
    qualities=[(t('Confidentiality','Confidentialité'),t('Role, organisation and resource controls.','Contrôles par rôle, structure et ressource.')),
               (t('Integrity','Intégrité'),t('Immutable finalised records; attributable corrections.','Dossiers finalisés immuables ; corrections traçables.')),
               (t('Reliability','Fiabilité'),t('Persisted states, recovery and event consistency.','États persistés, reprise et cohérence des événements.')),
               (t('Usability','Ergonomie'),t('Clear role workspaces and responsive screens.','Espaces par rôle et écrans adaptatifs.')),
               (t('Responsiveness','Réactivité'),t('Efficient search, planning and user updates.','Recherche, planning et actualisations efficaces.')),
               (t('Maintainability','Maintenabilité'),t('Modular services, tests and versioned migrations.','Services modulaires, tests et migrations versionnées.'))]
    for i,(title,body) in enumerate(qualities):
        d.card(s,64+(i%3)*392,235+(i//3)*190,368,170,title,body,size=22)

    s=d.new('technology',('Technology choices and justification','Choix technologiques et justification'),('3 · Technology choices','3 · Choix technologiques'))
    rows=[['TypeScript · React',t('User interface','Interface utilisateur'),t('Typed contracts and reusable components.','Contrats typés et composants réutilisables.')],
          ['Java 21 · Spring Boot',t('Backend services','Services backend'),t('REST, validation and business-domain separation.','REST, validation et séparation métier.')],
          ['PostgreSQL · Flyway',t('Persistence','Persistance'),t('Transactions and controlled schema changes.','Transactions et évolution maîtrisée des schémas.')],
          ['Kafka',t('Domain events','Événements métier'),t('Decouple updates and notifications.','Découpler les mises à jour et notifications.')],
          ['SeaweedFS · S3',t('Document storage','Stockage documentaire'),t('Private file bytes behind authorised APIs.','Fichiers privés derrière des API autorisées.')]]
    d.table(s,[t('Language / technology','Langage / technologie'),t('Use','Usage'),t('Reason for the choice','Justification')],rows,[352,280,480],row_height=66,size=21)
    d.caption(s,'Tools: Git · Maven · Vite · Vitest · Playwright. Redis: bounded technical functions.','Outils : Git · Maven · Vite · Vitest · Playwright. Redis : usages techniques ciblés.')

    s=d.new('architecture',('Architecture of the solution','Architecture de la solution'),('4 · Architecture and design','4 · Architecture et conception'))
    d.card(s,64,253,236,150,'React + TypeScript',t('Role workspaces','Espaces par rôle'),size=21)
    d.card(s,354,253,236,150,'API Gateway',t('Session and routing','Session et routage'),True,21)
    d.arrow(s,300,327,354,327)
    s.line(590,327,630,327,C['mint'],2)
    s.line(630,276,630,518,C['mint'],2)
    groups=[(t('Identity and organisations','Identité et structures'),'Auth · Organisation'),
            (t('Patient journey','Parcours patient'),'Patient · Scheduling · Clinical'),
            (t('Collaboration and documents','Collaboration et documents'),'Communication · File · Notification')]
    for i,(title,body) in enumerate(groups):
        y=228+i*112
        d.arrow(s,630,y+48,674,y+48)
        d.card(s,674,y,542,98,title,body,size=19)
    d.card(s,64,444,526,107,'Eureka · Config Server',t('Discovery and shared configuration','Découverte et configuration centralisée'),size=20)
    s.rect(64,585,1152,48,'EAF0E8',radius=14)
    s.text(87,597,1110,t('Service-owned PostgreSQL databases · Kafka · Redis · private SeaweedFS','Bases PostgreSQL par service · Kafka · Redis · SeaweedFS privé'),22)

    s=d.new('design',('Design: appointment-to-consultation sequence','Conception : du rendez-vous à la consultation'),('4 · Relevant design diagram','4 · Diagramme de conception'))
    centers=[185,495,805,1115]
    for x,label in zip(centers,[t('Interface','Interface'),'Scheduling','Clinical','Kafka']):
        s.rect(x-105,216,210,51,C['teal'] if label=='Clinical' else C['white'],C['line'],12)
        s.text(x-83,230,170,label,23,C['ivory'] if label=='Clinical' else C['text'],serif=True)
        s.line(x,267,x,603,C['muted'],1,.4)
    calls=[(0,1,t('1. Book and confirm','1. Réserver et confirmer')),
           (0,1,t('2. Check in and start','2. Accueillir et démarrer')),
           (0,2,t('3. Create and record consultation','3. Créer et renseigner la consultation')),
           (0,2,t('4. Finalise the consultation','4. Finaliser la consultation')),
           (2,3,t('5. Finalisation event','5. Événement de finalisation')),
           (3,1,t('6. Complete the appointment','6. Terminer le rendez-vous'))]
    for i,(a,b,label) in enumerate(calls):
        y=307+i*51
        d.arrow(s,centers[a],y,centers[b],y)
        s.text(min(centers[a],centers[b])+13,y-27,abs(centers[a]-centers[b])-23,label,18)
    d.caption(s,'Actors change at the interface: reception handles arrival; the doctor records and finalises care.','Côté interface : le secrétariat gère l’arrivée ; le médecin renseigne et finalise les soins.')

    s=d.new('features',('Principal features developed','Principales fonctionnalités développées'),('5 · Implementation and demonstration','5 · Réalisation et démonstration'))
    features=[(t('Appointments','Rendez-vous'),t('Book an available slot and record the patient’s arrival.','Réserver un créneau et enregistrer l’arrivée du patient.')),
              (t('Consultation','Consultation'),t('Record diagnosis and treatment, then finalise the consultation.','Renseigner le diagnostic et le traitement, puis finaliser.')),
              (t('Collaboration','Collaboration'),t('Message, share selected information and revoke access.','Échanger, partager des informations ciblées et révoquer.'))]
    for i,(title,detail) in enumerate(features):
        x=64+i*392
        s.text(x,233,368,title,29,serif=True)
        s.rect(x,292,368,207,C['white'],C['line'],16)
        s.rect(x+1,293,366,24,'EAF0E8',radius=14)
        screen_titles=[t('Appointment calendar','Planning des rendez-vous'),t('Consultation workspace','Espace de consultation'),t('Sharing details','Détail du partage')]
        s.text(x+22,353,324,screen_titles[i],24,C['muted'],serif=True)
        s.text(x+22,406,324,t('Real capture to insert','Capture réelle à intégrer'),18,C['muted'])
        s.text(x+2,528,364,detail,23,C['text'],leading=1.3)
    d.caption(s,'Also integrated: organisation/staff administration, patient registry, private files and patient notifications.','Également intégrés : structures et personnel, registre patient, fichiers privés et notifications patient.')

    s=d.new('demo',('Application demonstration','Démonstration de l’application'),('5 · Implementation and demonstration','5 · Réalisation et démonstration'),True)
    scenes=[('00:00–00:08',t('Clinic and actors','Structure et acteurs')),
            ('00:08–00:35',t('Book and check in','Réserver et accueillir')),
            ('00:35–01:05',t('Consultation and document','Consultation et document')),
            ('01:05–01:40',t('Message and share','Échanger et partager')),
            ('01:40–02:00',t('Revoke and verify denial','Révoquer et constater le refus'))]
    for i,(stamp,label) in enumerate(scenes):
        y=243+i*73
        s.text(68,y,310,stamp,17,C['mint'],bold=True)
        s.text(68,y+27,310,label,23,C['ivory'],serif=True)
    s.rect(410,235,806,365,C['teal'],'305052',20)
    s.text(450,274,714,t('One patient, one connected journey','Un patient, un parcours connecté'),35,C['ivory'],serif=True)
    s.text(450,371,714,'02:00',78,C['mint'],serif=True)
    s.text(450,486,714,t('Recording to insert','Enregistrement à intégrer'),27,C['ivory'])
    s.text(450,540,714,t('Synthetic data · clearly identified actor switches','Données fictives · changements d’acteur identifiés'),20,C['mint'])
    d.caption(s,'Short edit inside the 10-minute presentation; complete use-case video delivered separately.','Montage court inclus dans les 10 minutes ; vidéo complète des cas livrée séparément.')

    s=d.new('results',('Work completed and results obtained','Bilan des travaux et résultats obtenus'),('Conclusion and perspectives','Conclusion et perspectives'))
    d.three(s,[(t('Designed','Concevoir'),t('Defined actors, V1 scope, business rules and service responsibilities.','Définition des acteurs, du périmètre V1, des règles métier et des responsabilités.')),
               (t('Integrated','Intégrer'),t('Connected the existing interface to APIs, persisted patient workflows and private documents.','Connexion de l’interface aux API, persistance du parcours patient et documents privés.')),
               (t('Verified','Vérifier'),t('Checked the core journey, access boundaries and recovery paths.','Vérification du parcours principal, des limites d’accès et des reprises.'))])
    d.caption(s,'Outcome: an integrated V1 foundation. Complete Azure release and final whole-app acceptance remain open.','Résultat : un socle V1 intégré. Livraison Azure et recette globale finale encore à terminer.')

    s=d.new('skills',('Skills gained during the internship','Compétences acquises durant le stage'),('Conclusion and perspectives','Conclusion et perspectives'))
    d.three(s,[(t('Analysis and design','Analyse et conception'),t('Translate needs into use cases.\nDefine domain boundaries.\nModel business information.','Traduire les besoins en cas d’utilisation.\nDélimiter les domaines métier.\nModéliser les informations.')),
               (t('Full-stack integration','Intégration full-stack'),t('Java/Spring Boot and React/TypeScript.\nDatabase migrations.\nAPIs and event-based exchanges.','Java/Spring Boot et React/TypeScript.\nMigrations de données.\nAPI et échanges événementiels.')),
               (t('Quality and working method','Qualité et organisation'),t('Diagnose integration issues.\nTest success and denial paths.\nPlan verifiable steps and document decisions.','Diagnostiquer les erreurs.\nTester les succès et les refus.\nPlanifier des étapes vérifiables et documenter.'))])

    s=d.new('future',('Improvements and possible extensions','Améliorations et évolutions possibles'),('Conclusion and perspectives','Conclusion et perspectives'))
    d.three(s,[(t('Complete delivery','Finaliser la livraison'),t('Finish Azure runtime, CI/CD, HTTPS and final acceptance.','Achever l’exécution Azure, CI/CD, HTTPS et la recette finale.')),
               (t('Improve operation','Renforcer l’exploitation'),t('Monitoring, recovery, central audit collection and operational file scanning.','Supervision, reprise, collecte centrale des audits et analyse opérationnelle des fichiers.')),
               (t('Extend the product','Faire évoluer le produit'),t('Evaluate laboratory, billing and further integrations after validating V1.','Étudier laboratoire, facturation et autres intégrations après validation de la V1.'))])

    s=d.new('closing',('Thank you.','Merci.'),('Sahha · Engineering internship','Sahha · Stage ingénieur'),True)
    s.text(64,230,860,t('Thank you.','Merci.'),105,serif=True)
    s.text(68,390,750,t('Questions and discussion','Questions et discussion'),33,C['mint'])
    s.text(68,528,760,'Mohamed Fares Jebali · Peregrine IT · ESPRIT',19,C['ivory'])
    theme.constellation(s,1050,360,.74)

    s=d.new('usecases',('Use-case diagram','Diagramme de cas d’utilisation'),('Appendix A1 · Design','Annexe A1 · Conception'))
    s.rect(360,211,856,407,None,C['line'],18)
    s.text(389,224,785,t('Sahha V1 system','Système Sahha V1'),24,serif=True)
    actors=[t('Platform admin','Admin. plateforme'),t('Organisation admin','Admin. structure'),t('Receptionist','Secrétaire'),t('Doctor','Médecin'),t('Patient','Patient')]
    usecases=[t('Create organisations','Créer les structures'),t('Manage staff and departments','Gérer personnel et services'),t('Register and schedule patients','Inscrire et planifier les patients'),t('Consult, document and collaborate','Consulter, documenter et collaborer'),t('View profile and appointments','Consulter profil et rendez-vous')]
    for i,(actor,usecase) in enumerate(zip(actors,usecases)):
        y=277+i*66
        s.ellipse(86,y-9,14,14,None,C['muted'])
        s.line(93,y+5,93,y+27,C['muted'],1.5)
        s.line(80,y+13,106,y+13,C['muted'],1.5)
        s.line(93,y+27,82,y+39,C['muted'],1.5)
        s.line(93,y+27,104,y+39,C['muted'],1.5)
        s.text(124,y+2,218,actor,20)
        s.line(338,y+16,459,y+16,C['mint'],2)
        s.ellipse(459,y-8,680,51,C['white'],C['line'])
        s.text(486,y+3,625,usecase,22)

    s=d.new('model',('Conceptual domain model','Modèle conceptuel des données'),('Appendix A2 · Design','Annexe A2 · Conception'))
    for x,title,body in [(64,'Patient',t('Administrative identity','Identité administrative')),(456,t('Appointment','Rendez-vous'),t('Patient · doctor · structure · status','Patient · médecin · structure · état')),(848,t('Consultation','Consultation'),t('Clinical information · finalisation','Données cliniques · finalisation'))]:
        d.card(s,x,260,368,174,title,body,x==456,size=23)
    d.arrow(s,432,345,456,345)
    d.arrow(s,824,345,848,345)
    d.card(s,64,478,1152,124,t('Documents, organisations and memberships','Documents, structures et affectations'),t('Documents reference their clinical context; memberships establish the organisation and role.','Les documents référencent leur contexte clinique ; les affectations définissent la structure et le rôle.'),size=23)
    d.caption(s,'Conceptual ID references across domains; each service owns its database.','Références conceptuelles par identifiant ; chaque service reste propriétaire de sa base.')

    def flow(s,labels,title,detail):
        for i,label in enumerate(labels):
            x=64+i*236
            if i<4:d.arrow(s,x+208,343,x+236,343)
            s.rect(x,278,208,130,C['teal'] if i==2 else C['white'],C['line'],16)
            s.text(x+21,311,166,label,24,C['ivory'] if i==2 else C['text'],serif=True)
        d.card(s,64,468,1152,131,title,detail,size=23)

    s=d.new('authorization',('Resource authorisation','Autorisation sur les ressources'),('Appendix A3 · Security','Annexe A3 · Sécurité'))
    flow(s,[t('Identity','Identité'),t('Current session','Session active'),t('Organisation','Structure'),t('Resource rule','Droit ressource'),t('Allow or deny','Autoriser ou refuser')],
         t('The backend makes the decision','Le backend prend la décision'),t('A role alone is insufficient: membership, care relationships and explicit grants constrain access.','Le rôle seul ne suffit pas : affectation, relation de soins et droits explicites limitent l’accès.'))

    s=d.new('events',('Events and recovery','Événements et reprise'),('Appendix A4 · Integration','Annexe A4 · Intégration'))
    flow(s,[t('Business change','Évolution métier'),'Outbox','Kafka',t('Consumer','Consommateur'),t('User update','Actualisation')],
         t('Preserve business consistency','Préserver la cohérence métier'),t('The owning service commits its change. Consumers handle retries and restore the user view from persisted state.','Le service propriétaire valide son changement. Les consommateurs gèrent les reprises et restaurent la vue depuis l’état persisté.'))

    s=d.new('deployment',('Target native Azure deployment','Déploiement natif Azure cible'),('Appendix A5 · Delivery','Annexe A5 · Livraison'))
    d.card(s,64,245,294,168,t('Browser','Navigateur'),t('Frontend and API calls','Interface et appels API'),size=24)
    d.arrow(s,358,329,398,329)
    d.card(s,398,245,380,168,'HTTPS · Gateway',t('Reverse proxy and application entry','Proxy inverse et entrée applicative'),True,24)
    d.arrow(s,778,329,818,329)
    d.card(s,818,245,398,168,'Ubuntu · systemd',t('Native Java services','Services Java natifs'),size=24)
    d.card(s,64,458,1152,144,t('Private dependencies','Dépendances privées'),t('PostgreSQL · Redis · Kafka · SeaweedFS. Earlier infrastructure checks exist; final application release acceptance remains pending.','PostgreSQL · Redis · Kafka · SeaweedFS. Des contrôles d’infrastructure existent ; la recette applicative finale reste à terminer.'),size=23)

    s=d.new('pipeline',('Target build and release pipeline','Chaîne de compilation et livraison cible'),('Appendix A6 · Azure DevOps','Annexe A6 · Azure DevOps'))
    flow(s,[t('Build and test','Compiler et tester'),t('Versioned artifact','Artefact versionné'),t('Deploy','Déployer'),t('Readiness check','Contrôle de santé'),t('Rollback','Retour arrière')],
         t('Delivery design, still to validate','Conception de livraison à valider'),t('Runtime secrets remain outside the artifact. A successful pipeline run and release checks are not yet claimed.','Les secrets restent hors de l’artefact. L’exécution réussie du pipeline et la recette de livraison ne sont pas encore établies.'))

    s=d.new('captures',('Complete demonstration checklist','Liste des démonstrations complètes'),('Appendix A7 · Media','Annexe A7 · Supports'))
    cases=[t('Organisation and staff','Structure et personnel'),t('Appointment and arrival','Rendez-vous et arrivée'),t('Consultation and finalisation','Consultation et finalisation'),t('Private document','Document privé'),t('Doctor messaging','Messagerie entre médecins'),t('Referral and sharing','Orientation et partage'),t('Revocation and denial','Révocation et refus'),t('Patient self-service','Espace patient')]
    for i,title in enumerate(cases):
        y=229+i*47
        s.rect(64,y,1152,41,C['white'] if i%2==0 else 'EBF0E8',radius=8)
        s.text(84,y+8,106,f'UC-{i+1:02d}',19,bold=True)
        s.text(218,y+8,740,title,21)
        s.text(1011,y+9,182,t('To record','À enregistrer'),19,C['muted'])
    d.caption(s,'Capture real application outcomes using synthetic data; identify environment and release.','Capturer les résultats réels avec des données fictives ; identifier environnement et version.')

    s=d.new('coverage',('Coverage of the presentation brief','Correspondance avec la consigne'),('Appendix A8 · Requirements','Annexe A8 · Exigences'))
    sections=[(t('Introduction','Introduction'),'01'),(t('1. Project context','1. Cadre du projet'),'02–06'),(t('2. Requirements analysis','2. Analyse des besoins'),'07–09'),(t('3. Technology choices','3. Choix technologiques'),'10'),(t('4. Architecture and design','4. Architecture et conception'),'11–12 · A1–A2'),(t('5. Implementation and demonstration','5. Réalisation et démonstration'),'13–14'),(t('Conclusion and perspectives','Conclusion et perspectives'),'15–18')]
    for i,(section,pages) in enumerate(sections):
        y=230+i*52
        s.rect(64,y,1152,46,C['white'] if i%2==0 else 'EBF0E8',radius=10)
        s.text(87,y+9,880,section,23)
        s.text(997,y+10,198,pages,21,C['muted'])
    d.caption(s,'18 content requirements mapped. 09:00 content including 02:00 video + 01:00 buffer.','18 exigences de contenu couvertes. 09:00 dont 02:00 de vidéo + 01:00 de marge.')

    notes=speaker_notes(language)
    elapsed=0
    for i,slide in enumerate(d.slides):
        slide.start,slide.end=elapsed,elapsed+slide.seconds
        if not slide.appendix:elapsed=slide.end
        slide.requirements=[code for code,_,keys in REQUIREMENTS if slide.key in keys]
        label=t('Appendix — outside the timed route.','Annexe — hors du parcours chronométré.') if slide.appendix else f'{clock(slide.start)}–{clock(slide.end)} · {slide.seconds} s'
        slide.notes=label+'\n'+notes[slide.key]
        line,color=(C['teal'],C['mint']) if slide.dark else (C['line'],C['muted'])
        slide.line(64,665,1216,665,line)
        footer=t('SAHHA · ENGINEERING INTERNSHIP','SAHHA · STAGE INGÉNIEUR')
        footer+='  /  '+(f'A{i-MAIN+1}' if slide.appendix else f'{clock(slide.start)}–{clock(slide.end)}')
        slide.text(64,681,1020,footer,12,color)
        slide.text(1135,678,81,f'{i+1:02d} / {len(d.slides):02d}',14,color)
        for node in slide.nodes:
            if node['kind']=='text':node['language']=slide.language
    assert elapsed==540 and len(d.slides)==26
    assert set(code for s in d.slides for code in s.requirements)=={r[0] for r in REQUIREMENTS}
    return d.slides


def speaker_notes(language):
    pairs={
      'intro':('Sahha is a web platform for healthcare management and medical collaboration. It connects organisation administration, appointments, consultations and controlled information sharing. I developed and integrated its first coherent version during my engineering internship.',
               'Sahha est une plateforme web de gestion des structures de santé et de collaboration médicale. Elle relie la gestion, les rendez-vous, les consultations et le partage maîtrisé des informations. Mon stage porte sur la conception et l’intégration d’une première version cohérente.'),
      'company':('Peregrine IT is a small startup in Bekalta specialising in custom web applications. It develops solutions around client needs. During my two-month internship, supervised by Zouaii Tarek, my assignment focused on analysing, designing and integrating Sahha.',
                 'Peregrine IT est une petite startup implantée à Bekalta, spécialisée dans les applications web sur mesure. Elle développe des solutions adaptées aux besoins de ses clients. Mon stage de deux mois, encadré par Zouaii Tarek, porte sur l’analyse, la conception et l’intégration de Sahha.'),
      'problem':('Several professionals work around the same patient. The challenge is to connect administrative actions, care and collaboration in a coherent journey. Each actor needs useful information, while responsibilities and clinical confidentiality remain clearly separated.',
                 'Plusieurs professionnels interviennent autour du même patient. La problématique consiste à relier la gestion administrative, les soins et la collaboration dans un parcours cohérent. Chaque acteur doit disposer des informations utiles, avec des responsabilités clairement définies.'),
      'existing':('The starting point was an approved React prototype with role-specific workspaces and visual workflows. Its strength was a coherent interface. However, simulated data did not prove persistence, business consistency or authorisation. I retained that interface and worked on real APIs, service-owned data and verifiable workflows. This assessment concerns the actual project baseline, not an undocumented market study.',
                  'Le point de départ était un prototype React approuvé, avec des espaces par rôle et des parcours visuels. Son atout était une interface cohérente. En revanche, les données simulées ne prouvaient ni la persistance ni les règles métier. J’ai conservé cette base pour la relier aux API, aux données persistées et aux contrôles du backend.'),
      'solution':('The proposed solution brings together three areas: managing the organisation and schedules, documenting care, and supporting collaboration. Version 1 follows a complete patient journey. It avoids expanding into unrelated hospital modules before the core workflow is integrated.',
                  'La solution proposée réunit trois axes : gérer la structure et les rendez-vous, documenter les soins et faciliter la collaboration. La version 1 suit un parcours patient complet. Les modules hospitaliers supplémentaires sont différés pour concentrer le travail sur un socle cohérent.'),
      'method':('I used an incremental approach. I analysed the actors and rules, designed the domains and contracts, integrated one functional slice, then ran the relevant checks. Decisions and results were documented before moving forward. This method helped identify integration problems early.',
                'J’ai adopté une démarche incrémentale. J’ai analysé les acteurs et les règles, conçu les domaines et les contrats, intégré une tranche fonctionnelle, puis exécuté les vérifications adaptées. Les décisions et les résultats étaient documentés avant de poursuivre. Cette organisation permet de détecter progressivement les difficultés d’intégration.'),
      'actors':('There are five main actors. Platform administration creates organisations; organisation administration manages the team. Reception handles administrative patients and visits. Doctors manage clinical care and collaboration. Patients access their own limited portal. A single user can hold different memberships in different organisations.',
                'Le système comporte cinq acteurs. L’administration plateforme crée les structures ; l’administration de structure gère l’équipe. Le secrétariat traite les patients administratifs et les rendez-vous. Le médecin gère les soins et la collaboration. Le patient dispose de son espace personnel limité.'),
      'functional':('The functional requirements cover authentication, organisation and staff management, patient registration and scheduling. They also include consultation, finalisation, documents, communication and explicit sharing. Patient self-service and notifications complete the journey. These are the actions the application must support for its actors.',
                    'Les besoins fonctionnels couvrent l’authentification, la gestion de la structure et du personnel, les patients et la planification. Ils comprennent aussi la consultation, la finalisation, les documents, la communication et le partage explicite. L’espace patient et les notifications complètent le parcours.'),
      'quality':('The non-functional requirements describe how the solution must behave: protect information, preserve record integrity, recover consistently, remain usable on different screens and support maintenance. They guide access-denial checks, finalisation rules, responsive layouts and integration testing.',
                 'Les besoins non fonctionnels décrivent la qualité attendue : protéger les informations, préserver l’intégrité des dossiers, assurer une reprise cohérente et faciliter l’utilisation et la maintenance. Ils orientent les tests de refus, les règles de finalisation, les écrans adaptatifs et les vérifications d’intégration.'),
      'technology':('React and TypeScript preserve the existing component-based interface while improving typed API integration. Java and Spring Boot support REST services, validation and security. PostgreSQL provides transactions; Flyway versions schema changes. Kafka decouples domain events and notifications. SeaweedFS stores private document bytes behind authorised APIs. Git, Maven, Vite, Vitest and Playwright support development and verification. Each choice addresses an identified need.',
                    'React et TypeScript préservent les composants existants et facilitent les contrats API typés. Java et Spring Boot structurent les services REST, la validation et la sécurité. PostgreSQL apporte les transactions ; Flyway versionne les schémas. Kafka découple les événements et les notifications. SeaweedFS stocke les documents privés derrière des API autorisées. Git, Maven, Vite, Vitest et Playwright accompagnent le développement et les vérifications.'),
      'architecture':('The browser uses a single gateway. Behind it, services follow business responsibilities: identity and organisations, the patient journey, collaboration and files. Each service owns its database. Kafka carries events; private storage holds document bytes. Eureka and Config Server provide discovery and configuration. This separation supports independent evolution while keeping internal dependencies private.',
                      'Le navigateur passe par une passerelle unique. Les services suivent les responsabilités métier : identité et structures, parcours patient, collaboration et documents. Chacun possède ses données. Kafka transporte les événements et le stockage privé conserve les fichiers. Eureka et Config Server assurent la découverte et la configuration. Cette séparation facilite l’évolution des domaines.'),
      'design':('The sequence follows an appointment into a consultation. The interface books and confirms the visit, records arrival and starts care. Clinical then creates and records the consultation. Finalisation emits an event through Kafka, allowing Scheduling to complete the appointment. The appendix includes use-case and conceptual data diagrams for the actors and relationships.',
                'Cette séquence suit le passage du rendez-vous à la consultation. L’interface permet de réserver, de confirmer, d’enregistrer l’arrivée et de démarrer la visite. Le service clinique crée et renseigne la consultation. Sa finalisation émet un événement via Kafka ; la planification peut alors terminer le rendez-vous. Les cas d’utilisation et le modèle conceptuel figurent en annexe.'),
      'features':('The implementation connects appointment management, the clinical workspace and collaboration. Reception uses availability, booking and arrival states. The doctor records diagnosis and treatment, then finalises the consultation. Collaboration provides messages and scoped, revocable sharing. Organisation administration, patient registration, private files and patient notifications support these flows. Genuine screenshots will illustrate the corresponding results.',
                  'La réalisation relie la gestion des rendez-vous, l’espace clinique et la collaboration. Le secrétariat utilise les disponibilités, la réservation et l’arrivée. Le médecin renseigne le diagnostic et le traitement, puis finalise la consultation. La collaboration propose les messages et le partage révocable. La gestion de structure, les patients, les documents et les notifications complètent ces fonctions.'),
      'demo':('We will follow the same synthetic patient through booking, arrival, consultation and collaboration. Watch the actor change from receptionist to doctor, then to the recipient of the shared information. The final step revokes that grant and demonstrates that a new protected read is denied.',
               'Nous allons suivre le même patient fictif : réservation, arrivée, consultation puis collaboration. Le parcours passe du secrétariat au médecin, puis au destinataire des informations partagées. La dernière étape révoque ce droit et permet de constater le refus d’une nouvelle lecture protégée.'),
      'results':('The work produced a defined V1 scope, a domain architecture, integrated interfaces and persisted patient workflows. Verification addressed successful operations, record integrity and unauthorised access. The result is an integrated foundation for administration and care. Complete Azure delivery and final whole-application acceptance remain to be finished.',
                  'Les travaux ont produit un périmètre V1, une architecture métier, des interfaces intégrées et des parcours persistés. Les vérifications portent sur les opérations, l’intégrité des dossiers et les refus d’accès. Le résultat est un socle intégré pour la gestion et les soins. La livraison Azure et la recette globale finale restent à terminer.'),
      'skills':('The internship strengthened my skills in requirements analysis, domain design and full-stack integration. I also learned to diagnose interactions between APIs, databases and events. Working in verifiable increments improved my planning, testing and technical documentation.',
                'Le stage a renforcé mes compétences en analyse des besoins, conception métier et intégration full-stack. J’ai aussi appris à diagnostiquer les interactions entre API, bases de données et événements. Le travail par étapes vérifiables a amélioré mon organisation, mes tests et ma documentation.'),
      'future':('The immediate priority is final delivery and acceptance. Operational improvements include monitoring, recovery, central audit collection and file scanning. Laboratory, billing or further integrations can then be evaluated against actual needs without weakening the V1 foundation.',
                'La priorité est de finaliser la livraison et la recette. Les améliorations concernent ensuite la supervision, la reprise, les audits et l’analyse des fichiers. Les modules laboratoire, facturation ou d’autres intégrations pourront être étudiés selon les besoins, après validation du socle V1.'),
      'closing':('Thank you for your attention.','Merci pour votre attention.')
    }
    extra={
      'usecases':('The use-case diagram associates each actor with its primary responsibility. Authentication and backend authorisation apply across all protected actions.','Le diagramme associe chaque acteur à sa responsabilité principale. L’authentification et les contrôles backend s’appliquent aux opérations protégées.'),
      'model':('This is a conceptual model, not a shared physical database. Appointment and consultation references use identifiers across independently owned service databases.','Il s’agit d’un modèle conceptuel, pas d’une base physique commune. Les liens entre rendez-vous et consultation utilisent des identifiants entre bases indépendantes.'),
      'authorization':('Session, organisation and resource rules are evaluated on the backend. An administrative role or a conversation does not itself grant clinical access.','Le backend évalue la session, la structure et les droits sur la ressource. Un rôle administratif ou une conversation ne donne aucun accès clinique implicite.'),
      'events':('Use finalisation as an example of persisted business state, an outbox event and a consumer updating another domain.','Prendre la finalisation comme exemple d’état métier persisté, d’événement outbox et de mise à jour d’un autre domaine par un consommateur.'),
      'deployment':('Target Azure architecture. Prior infrastructure evidence exists; the full application release is not yet accepted.','Architecture Azure cible. Des preuves d’infrastructure existent ; la livraison applicative complète n’est pas encore validée.'),
      'pipeline':('Target Azure DevOps delivery design. Successful pipeline execution and final release acceptance are still pending.','Conception cible de la livraison Azure DevOps. L’exécution réussie et la recette finale restent à vérifier.'),
      'captures':('All eight genuine use-case captures remain pending. The complete recording is separate from the two-minute speaking edit.','Les huit captures réelles restent à réaliser. L’enregistrement complet est distinct du montage de deux minutes.'),
      'coverage':('Both supplied screenshots are mapped to the main slides and supporting diagrams. Timing is an allocation and still requires rehearsal.','Les deux captures de consigne sont reliées aux diapositives et aux diagrammes. Le minutage constitue une allocation à vérifier en répétition.')
    }
    pairs.update(extra)
    return {key:pair[0 if language=='en' else 1] for key,pair in pairs.items()}
