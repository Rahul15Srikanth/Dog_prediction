VACCINE_MAPPING = {
    "Labrador Retriever": ["Rabies", "Distemper", "Parvovirus", "Adenovirus"],
    "German Shepherd": ["Rabies", "DHPP", "Bordetella"],
    "Golden Retriever": ["Rabies", "Distemper", "Parvovirus"],
    "French Bulldog": ["Rabies", "DHPP", "Leptospirosis"],
    "Bulldog": ["Rabies", "DHPP", "Lyme Disease"],
    "Poodle": ["Rabies", "Distemper", "Parvovirus", "Bordetella"],
    "Beagle": ["Rabies", "DHPP", "Canine Influenza"],
    "Rottweiler": ["Rabies", "Parvovirus", "Distemper", "Leptospirosis"],
    "German Shorthaired Pointer": ["Rabies", "DHPP", "Lyme Disease"],
    "Dachshund": ["Rabies", "DHPP", "Parvovirus"]
}

def get_vaccines(breed):
    """
    Returns the recommended vaccines specific to that breed.
    """
    return VACCINE_MAPPING.get(breed, ["Rabies", "DHPP", "Parvovirus"])
