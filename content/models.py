from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=255)
    parent = models.ForeignKey(
        "self",
        null=True,
        blank=True,
        on_delete=models.CASCADE,
        related_name="children",
    )

    class Meta:
        ordering = ["name"]
        verbose_name_plural = "categories"

    def get_full_path(self) -> str:
        parts = []
        current = self

        while current is not None:
            parts.append(current.name)
            current = current.parent

        return " > ".join(reversed(parts))

    def __str__(self) -> str:
        return self.get_full_path()


class Article(models.Model):
    title = models.CharField(max_length=255)
    content = models.TextField()
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name="articles",
    )

    class Meta:
        ordering = ["title"]

    def __str__(self) -> str:
        return self.title
