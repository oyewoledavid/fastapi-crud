# @router.get("/")
# def get_posts(db: Session = Depends(get_db), limit: int = 10, skip: int = 0,search: Optional[str] = ""):

#     posts = db.query(models.Post).filter(models.Post.title.contains(search)).limit(limit).offset(skip).all()
    
#     results = db.query(models.Post, func.count(models.Vote.post_id).label("votes"))
#     results = results.join(models.Vote, models.Vote.post_id == models.Post.id, isouter=True).group_by(models.Post.id).all()

#     # convert SQLAlchemy results (Post, votes) into JSON-serializable dicts
#     output = []
#     for post, votes in results:
#         output.append({
#             "id": post.id,
#             "title": post.title,
#             "content": post.content,
#             "published": post.published,
#             "created_at": post.created_at,
#             "owner_id": getattr(post, "owner_id", None),
#             "votes": votes,
#         })

#     return output