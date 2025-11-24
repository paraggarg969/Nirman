"""
Simple test script to verify the scoring engine works correctly
Run this after installing dependencies to test the scoring functionality
"""

from scoring_engine import ScoringEngine

# Sample transcript from the case study
sample_transcript = """Hello everyone, myself Muskan, studying in class 8th B section from Christ Public School. 

I am 13 years old. I live with my family. There are 3 people in my family, me, my mother and my father.

One special thing about my family is that they are very kind hearted to everyone and soft spoken. One thing I really enjoy is play, playing cricket and taking wickets.

A fun fact about me is that I see in mirror and talk by myself. One thing people don't know about me is that I once stole a toy from one of my cousin.

My favorite subject is science because it is very interesting. Through science I can explore the whole world and make the discoveries and improve the lives of others. 

Thank you for listening."""

def test_scoring():
    print("=" * 60)
    print("Testing Nirmaan AI Scoring Engine")
    print("=" * 60)
    print()
    
    try:
        print("Initializing scoring engine...")
        engine = ScoringEngine()
        print("✓ Scoring engine initialized successfully")
        print()
        
        print("Calculating scores for sample transcript...")
        print("-" * 60)
        result = engine.calculate_scores(sample_transcript)
        
        print(f"\nOverall Score: {result['overall_score']:.2f} / 100")
        print(f"Word Count: {result['word_count']}")
        print(f"Sentence Count: {result['sentence_count']}")
        print()
        
        print("Per-Criterion Scores:")
        print("-" * 60)
        for criterion in result['criteria']:
            print(f"\n{criterion['criterion']}: {criterion['score']:.2f} / {criterion['max_score']}")
            for key, detail in criterion['details'].items():
                print(f"  - {key}: {detail['score']:.2f} / {detail['max_score']}")
                print(f"    Feedback: {detail['feedback']}")
        
        print()
        print("=" * 60)
        print("✓ Test completed successfully!")
        print("=" * 60)
        
        return True
        
    except Exception as e:
        print(f"\n✗ Error during testing: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_scoring()
    exit(0 if success else 1)


