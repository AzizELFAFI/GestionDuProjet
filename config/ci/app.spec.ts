import { TestBed } from '@angular/core/testing';
import { provideRouter } from '@angular/router';
import { App } from './app';
describe('Gestion de projet', () => {
  beforeEach(async () => {
    await TestBed.configureTestingModule({imports:[App],providers:[provideRouter([])]}).compileComponents();
  });
  it('initialise la racine', () => expect(TestBed.createComponent(App).componentInstance).toBeTruthy());
  it('affiche les quatre liens du menu', () => {
    const view = TestBed.createComponent(App);
    view.detectChanges();
    const links = Array.from(view.nativeElement.querySelectorAll('nav a') as NodeListOf<HTMLAnchorElement>);
    expect(links.length).toBe(4);
    expect(links.map(a=>a.getAttribute('href'))).toContain('/entreprises');
  });
});
