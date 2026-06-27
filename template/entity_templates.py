from dataclasses import dataclass

@dataclass(frozen=True)
class Artist:
    ArtistId: int
    Name: str
    def __str__(self): return self.Name

@dataclass(frozen=True)
class Genre:
    GenreId: int
    Name: str
    def __str__(self): return self.Name

@dataclass(frozen=True)
class Album:
    AlbumId: int
    Title: str
    ArtistId: int
    def __str__(self): return self.Title

@dataclass(frozen=True)
class Customer:
    CustomerId: int
    FirstName: str
    LastName: str
    Country: str
    def __str__(self): return f"{self.LastName} {self.FirstName}"
