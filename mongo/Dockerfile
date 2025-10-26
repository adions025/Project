FROM mongo:7.0

# Directorio de trabajo
WORKDIR /data/db

# Port def
EXPOSE 27017

# Entry
ENTRYPOINT ["docker-entrypoint.sh"]
CMD ["mongod", "--bind_ip_all"]
