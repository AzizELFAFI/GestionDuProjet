package tn.esprit.backend;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.transaction.annotation.Transactional;
import tn.esprit.backend.entity.Entreprise;
import tn.esprit.backend.service.IEntrepriseService;
import static org.junit.jupiter.api.Assertions.*;
@SpringBootTest
@Transactional
class EntrepriseTest {
 @Autowired IEntrepriseService service;
 @Test void insertionEtLecture(){
  Entreprise e = new Entreprise();
  e.setNom("Atlas"); e.setAdresse("Tunis");
  Entreprise saved=service.addEntreprise(e);
  assertNotNull(saved.getId());
  assertEquals("Atlas",service.getEntrepriseById(saved.getId()).getNom());
 }
}
