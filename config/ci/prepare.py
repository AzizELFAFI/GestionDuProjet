from pathlib import Path
p=Path('backend/pom.xml')
s=p.read_text()
if '<artifactId>h2</artifactId>' not in s:
 s=s.replace('<dependencies>','<dependencies>\n<dependency><groupId>com.h2database</groupId><artifactId>h2</artifactId><scope>test</scope></dependency>',1)
 s=s.replace('<plugins>','<plugins>\n<plugin><groupId>org.jacoco</groupId><artifactId>jacoco-maven-plugin</artifactId><version>0.8.13</version><executions><execution><goals><goal>prepare-agent</goal></goals></execution><execution><id>report</id><phase>verify</phase><goals><goal>report</goal></goals></execution></executions></plugin>',1)
 p.write_text(s)
p=Path('backend/src/main/resources/application.properties')
p.write_text('\n'.join(x for x in p.read_text().splitlines() if not x.startswith('spring.datasource.'))+'\n')
