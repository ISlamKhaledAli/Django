from django.urls import path
from .views import trainee_list, trainee_detail, TraineeByCourse

app_name = 'api'

# URL patterns for the API
urlpatterns = [
    # FBVs
    path('trainees/', trainee_list, name='trainee-list'),
    path('trainees/<int:pk>/', trainee_detail, name='trainee-detail'),
    
    # Generic View
    path('trainees/by-course/', TraineeByCourse.as_view(), name='trainee-by-course'),
]

"""
API Endpoints Generated:
- GET    /api/trainees/                    - List all trainees
- POST   /api/trainees/                    - Create a new trainee
- GET    /api/trainees/{id}/               - Retrieve a trainee
- PUT    /api/trainees/{id}/               - Update a trainee
- PATCH  /api/trainees/{id}/               - Partial update a trainee
- DELETE /api/trainees/{id}/               - Delete a trainee
- GET    /api/trainees/{id}/details/       - Custom details action
- GET    /api/trainees/by-course/          - Trainees grouped by course
- GET    /api/auth/                        - Browsable API auth endpoint
"""
