import re
from typing import List, Set
from pathlib import Path
import csv


# Curated list of common technical and professional skills
_KNOWN_SKILLS = {
	# Programming languages
	"python", "java", "javascript", "typescript", "csharp", "c#", "cpp", "c++", "ruby", "php", "swift",
	"kotlin", "go", "rust", "scala", "r", "matlab", "perl", "vb", "vbnet", "groovy", "dart", "objective-c",
	"clojure", "elixir", "haskell", "lua", "julia",
	
	# Web frameworks and libraries
	"react", "react.js", "react native", "angular", "angular.js", "vue", "vue.js", "django", "flask", "fastapi", 
	"spring", "springboot", "spring boot", "nodejs", "node.js", "node", "express", "express.js", 
	"laravel", "symfony", "asp.net", "aspnet", "asp", ".net", "nextjs", "next.js", "nuxt", "gatsby", "svelte", "ember",
	"rails", "ruby on rails",
	
	# Databases
	"sql", "mysql", "postgresql", "postgres", "mongodb", "oracle", "cassandra", "redis",
	"elasticsearch", "firebase", "sqlite", "mariadb", "dynamodb", "cosmosdb", "snowflake",
	"bigquery", "redshift", "hive", "hdfs", "rdbms", "dbms", "nosql", "memcached",
	
	# Cloud platforms and services
	"aws", "azure", "gcp", "google cloud", "heroku", "digitalocean", "linode", "vultr",
	"cloudflare", "ec2", "s3", "lambda", "rds", "ecs", "emr", "sqs", "sns",
	
	# DevOps and infrastructure
	"docker", "kubernetes", "k8s", "jenkins", "gitlab", "github", "git", "terraform",
	"ansible", "chef", "puppet", "circleci", "travis", "github actions", "nginx", "apache", "tomcat",
	"jira", "confluence", "slack", "prometheus", "grafana", "elk stack", "elasticsearch kibana",
	
	# Data and analytics
	"hadoop", "spark", "apache spark", "mapreduce", "yarn", "hive", "pig",
	"pandas", "numpy", "scipy", "scikit-learn", "scikit", "tensorflow", "keras", "pytorch", "torch",
	"tableau", "powerbi", "power bi", "looker", "splunk", "datadog", "newrelic", "dynatrace",
	"bigdata", "big data", "kafka", "airflow", "dbt",
	
	# Machine learning and AI
	"machine learning", "deep learning", "neural networks",
	"nlp", "natural language processing", "computer vision", "cv", "opencv", "cv2",
	"xgboost", "catboost", "lightgbm", "scikit-learn", "scikit",
	
	# APIs and protocols
	"rest", "restful", "rest api", "graphql", "grpc", "soap", "mqtt", "amqp", "rabbitmq",
	"kafka", "activemq", "api", "json", "xml", "protobuf", "avro", "websocket", "websockets",
	
	# Testing and QA
	"junit", "pytest", "mocha", "jest", "testing library", "selenium", "appium", "testng",
	"cucumber", "karate", "postman", "soapui", "jmeter", "loadrunner", "gatling",
	"qtp", "uft", "rft", "testing", "qa", "qaa", "tdd", "bdd",
	
	# Miscellaneous technical
	"linux", "windows", "macos", "mac os", "unix", "bash", "shell", "powershell", "zsh",
	"html", "html5", "css", "css3", "sass", "scss", "less", "bootstrap", "tailwind", "tailwindcss",
	"webpack", "gulp", "grunt", "vite", "parcel", "rollup",
	"npm", "yarn", "pnpm", "maven", "gradle", "pip", "poetry",
	"regex", "yaml", "yml", "toml", "ini", "json",
	"cors", "jwt", "oauth", "oauth2", "openid", "saml", "sso", "ldap", "activedirectory",
	"microservices", "monolith", "serverless", "ci", "cd", "cicd", "devops", "api gateway",
	"load balancing", "load balancer", "reverse proxy",
	"blockchain", "cryptocurrency", "ethereum", "bitcoin", "web3", "solidity",
	"iot", "iot.js", "embedded", "arduino", "raspberry pi",
	"security", "https", "ssl", "tls", "encryption", "hashing",
	
	# Additional technologies and tools
	"sql server", "asp core", ".net core", "mvc", "mvvm",
	"sap", "salesforce", "crm", "erp", "sap hana",
	"git", "svn", "bitbucket", "mercurial",
	"scrum", "agile", "kanban", "waterfall",
	"figma", "adobe xd", "sketch", "ui", "ux", "design",
}


# Enhance skills with any from jobs.csv that are clearly technical
def _build_skill_set() -> Set[str]:
	skills = set(_KNOWN_SKILLS)
	data_path = Path(__file__).parent / "data" / "jobs.csv"
	if not data_path.exists():
		return skills

	try:
		with data_path.open(newline='', encoding='utf-8') as f:
			reader = csv.DictReader(f)
			for row in reader:
				# ONLY use the Required Skills & Qualifications column
				text = row.get("Required Skills & Qualifications") or ''
				tokens = re.findall(r"[A-Za-z0-9+#\.\-]+", text)
				for t in tokens:
					tt = t.lower().strip(".,;:!?()[]{}+-")
					# Only add tokens that:
					# 1. Are clearly technical (contain symbols like +, #, .)
					# 2. Or are longer and likely specific skills
					if (len(tt) > 4 and not tt.isdigit() and 
					    not any(c in tt for c in ['+', '#', '.']) and
					    any(c.isdigit() for c in tt)):  # likely version numbers
						skills.add(tt)
	except Exception:
		return skills

	return skills


_JOB_KEYWORDS = _build_skill_set()


def extract_skills(text: str) -> List[str]:
	"""Strict skill extractor using ONLY curated skill list.

	Behavior:
	- Tokenizes on punctuation/whitespace
	- ONLY includes tokens in the strictly curated known skills set
	- Handles multi-word skills like "machine learning"
	- This ensures only actual, recognized skills are extracted
	- Filters out all irrelevant words, soft skills, and generic terms
	- Returns unique tokens preserving order
	"""
	if not text:
		return []

	text_lower = text.lower()
	skills = []
	seen = set()

	# First, extract multi-word skills from known skills
	multi_word_skills = sorted(
		[s for s in _KNOWN_SKILLS if ' ' in s or '-' in s],
		key=len,
		reverse=True
	)
	
	for skill in multi_word_skills:
		# Use word boundaries to match whole phrases (handle both spaces and hyphens)
		# Create a pattern that matches the skill with flexible separators
		normalized_pattern = skill.replace('-', r'[\s\-]').replace(' ', r'[\s\-]')
		pattern = r'\b' + normalized_pattern + r'\b'
		if re.search(pattern, text_lower):
			if skill not in seen:
				skills.append(skill)
				seen.add(skill)

	# Then tokenize for single-word skills
	tokens = re.findall(r"[A-Za-z0-9#+\-\.]+", text)
	tokens = [t.lower().strip(".,;:!?()[]{}") for t in tokens]

	# STRICT: ONLY include if it's in our curated known skills set
	# Do NOT add arbitrary words from job data
	for t in tokens:
		if t in seen or t.isdigit() or len(t) < 3:
			continue
		
		# Check single-word skills only if not part of multi-word skill
		if t in _KNOWN_SKILLS and '-' not in t and ' ' not in t:
			if t not in seen:
				seen.add(t)
				skills.append(t)

	return skills
