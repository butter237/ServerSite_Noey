from django.db import models

# Create your models here.
class Author(models.Model):
    first_name = models.CharField(max_length=150)
    last_name = models.CharField(max_length=200)
    email = models.CharField(max_length=150)

class Category(models.Model):
    name = models.CharField(max_length=100)

class Blog(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()  # ฟิลด์ข้อความยาว (ไม่มีจำกัดจำนวนตัวอักษร)
    like = models.IntegerField(default=0)  # ถ้าไม่ใส่ค่า → จะเริ่มที่ 0
    created_by = models.ForeignKey("blogs.Author", on_delete=models.PROTECT)
    # ForeignKey คือการเชื่อมความสัมพันธ์ "หลายต่อหนึ่ง" (Many-to-One)
    # on_delete=models.PROTECT → ป้องกันไม่ให้ลบนักเขียน ถ้ายังมีบทความที่เขียนโดยเขาอยู่
    create_date = models.DateTimeField(auto_now_add=True)
    categories = models.ManyToManyField("blogs.Category")

class Comment(models.Model):
    comment = models.CharField(max_length=200)
    blog = models.ForeignKey("blogs.Blog", on_delete=models.CASCADE)
    # on_delete=models.CASCADE → ถ้าบทความถูกลบ คอมเมนต์ทั้งหมดจะถูกลบตาม
    create_date = models.DateTimeField(auto_now_add=True)


