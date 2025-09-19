from flask import Flask, request, jsonify
from flask_cors import CORS
import psycopg2
import psycopg2.extras

app = Flask(__name__)
CORS(app)

DB_CONFIG = {
    'host': 'localhost',
    'database': 'me_api',  
    'user': 'postgres',          
    'password': 'root#2003',      
    'port': 5432
}

def get_db_connection():
    """Create and return a database connection"""
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        return conn
    except psycopg2.Error as e:
        print(f"Database connection error: {e}")
        return None

def execute_query(query, params=None, fetch=True):
    """Execute a database query and return results"""
    conn = get_db_connection()
    if not conn:
        return None
    
    try:
        with conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor) as cur:
            cur.execute(query, params)
            if fetch:
                result = cur.fetchall()
                conn.close()
                return result
            else:
                conn.commit()
                conn.close()
                return True
    except psycopg2.Error as e:
        print(f"Query execution error: {e}")
        conn.close()
        return None

@app.route('/health', methods=['GET'])
def health_check():
    """Check if the API is running and database is connected"""
    conn = get_db_connection()
    if conn:
        conn.close()
        return jsonify({
            'status': 'healthy',
            'message': 'API is running and database is connected',
        }), 200
    else:
        return jsonify({
            'status': 'unhealthy',
            'message': 'Database connection failed',
        }), 500




@app.route('/profile')
def get_profile():
    try:
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
        
        # Profile info
        cur.execute("SELECT * FROM profile WHERE id = 1")
        profile = cur.fetchone()
        
        # Skills
        cur.execute("SELECT * FROM skills WHERE profile_id = 1")
        skills = cur.fetchall()
        
        # Projects  
        cur.execute("SELECT * FROM projects WHERE profile_id = 1")
        projects = cur.fetchall()
        
        # Work experience
        cur.execute("SELECT * FROM work WHERE profile_id = 1")
        work = cur.fetchall()
        
        cur.close()
        conn.close()
        
        return jsonify({
            'profile': dict(profile) if profile else {},
            'skills': [dict(skill) for skill in skills],
            'projects': [dict(project) for project in projects], 
            'work': [dict(w) for w in work]
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/skills')
def get_skills():
    try:
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
        
        cur.execute("SELECT * FROM skills WHERE profile_id = 1")
        skills = cur.fetchall()
        
        conn.close()
        return jsonify([dict(skill) for skill in skills])
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/skills/top')
def get_top_skills():
    try:
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
        
        cur.execute("SELECT * FROM skills WHERE profile_id = 1 LIMIT 3")
        skills = cur.fetchall()
        
        conn.close()
        return jsonify([dict(skill) for skill in skills])
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/projects')
def get_projects():
    try:
        skill_filter = request.args.get('skill') 
        
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
        
        if skill_filter:
            # Simple filter by checking if skill name appears in title or description
            cur.execute("""
                SELECT * FROM projects 
                WHERE profile_id = 1 AND (title ILIKE %s OR description ILIKE %s)
            """, (f'%{skill_filter}%', f'%{skill_filter}%'))
        else:
            cur.execute("SELECT * FROM projects WHERE profile_id = 1")
        
        projects = cur.fetchall()
        conn.close()
        
        return jsonify([dict(project) for project in projects])
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Get work experience
@app.route('/work')
def get_work():
    try:
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
        
        cur.execute("SELECT * FROM work WHERE profile_id = 1")
        work = cur.fetchall()
        
        conn.close()
        return jsonify([dict(w) for w in work])
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Search endpoint
@app.route('/search')
def search():
    """Search across skills, projects, and work"""
    try:
        query = request.args.get('q', '')  # Example: /search?q=python
        
        if not query:
            return jsonify({'error': 'Please provide a search query'}), 400
        
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
        
        search_term = f'%{query}%'
        results = []
        
        # Search skills
        cur.execute("SELECT skill as name, 'skill' as type FROM skills WHERE profile_id = 1 AND skill ILIKE %s", (search_term,))
        results.extend(cur.fetchall())
        
        # Search projects
        cur.execute("SELECT title as name, 'project' as type FROM projects WHERE profile_id = 1 AND (title ILIKE %s OR description ILIKE %s)", (search_term, search_term))
        results.extend(cur.fetchall())
        
        # Search work
        cur.execute("SELECT position as name, 'work' as type FROM work WHERE profile_id = 1 AND (position ILIKE %s OR company ILIKE %s)", (search_term, search_term))
        results.extend(cur.fetchall())
        
        conn.close()
        
        return jsonify({
            'query': query,
            'results': [dict(result) for result in results],
            'count': len(results)
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
