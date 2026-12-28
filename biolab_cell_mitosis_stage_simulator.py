STAGES=[("G1 interphase",46,2,"Growth, organelles duplicate"),("S phase",46,4,"DNA replication"),("Prophase",46,4,"Chromosomes condense"),("Metaphase",46,4,"Align at equator"),("Anaphase",92,4,"Sister chromatids separate"),("Telophase",46,2,"Two nuclei reform (per nucleus)"),("Cytokinesis",46,2,"Two daughter cells")]
def main():
    total_minutes=60
    shares=[0.45,0.15,0.12,0.08,0.05,0.08,0.07]
    print("Human cell (2n=46) mitosis walkthrough, ~60 min M-phase model:")
    for (stage,chrom,dna,note),share in zip(STAGES,shares):
        print(f"{stage:16s} chromosomes={chrom:3d} DNA={dna}C  ~{share*total_minutes:.0f} min  {note}")
    print("Result: 2 genetically identical diploid daughter cells.")
    print("Meiosis contrast: 4 haploid cells (23 chromosomes each), genetic variation via crossing over.")
if __name__=="__main__": main()
