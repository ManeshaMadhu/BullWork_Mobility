# Vehicle RBAC API (Flask + MySQL) - Simple Version

## Quick start

1. Copy `.env.example` to `.env` and edit DB credentials if needed.
2. Start MySQL (option A: Docker compose provided).
   - `docker compose up -d db`
3. Create virtualenv and install:
   ```bash
   python -m venv venv
   source venv/bin/activate      # Linux/Mac
   venv\Scripts\activate       # Windows (PowerShell)
   pip install -r requirements.txt
   ```
4. Run the app:
   ```bash
   export DATABASE_URI="mysql+pymysql://vehuser:vehpass@127.0.0.1:3306/vehicledb"
   export JWT_SECRET="ChangeThisSecret"
   python app/app.py
   ```
5. Default admin (seeded):
   - email: admin@example.com
   - password: Admin@1234

## API Endpoints (examples)
- POST /api/auth/login
- POST /api/auth/register
- Admin-only: CRUD on /api/users and /api/vehicles
- Vehicle assignment: POST /api/vehicles/:id/assign

See the source files in `src/` for more details.
