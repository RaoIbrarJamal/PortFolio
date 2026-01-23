from django.db import models

# ===============================
# Main Field: Backend / DB Designing
# ===============================
class SubField(models.Model):
    FIELD_CHOICES = (
        ('BD', 'Backend'),
        ('DB', 'DB Designing'),
    )

    name = models.CharField(max_length=50, choices=FIELD_CHOICES, unique=True)

    def __str__(self):
        return self.get_name_display()


# ===============================
# Project Model
# ===============================
class Project(models.Model):
    subfield = models.ForeignKey( SubField, on_delete=models.CASCADE, related_name='projects')
    
    title = models.CharField(max_length=200)
    description = models.TextField()
    github_link = models.URLField(blank=True, null=True)
    linkedin_link = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.title


# ===============================
# Multiple Images for Project
# ===============================
class ProjectImage(models.Model):
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name='images'
    )
    image = models.ImageField(upload_to='sengineering/projects/')

    def __str__(self):
        return f"Image of {self.project.title}"
