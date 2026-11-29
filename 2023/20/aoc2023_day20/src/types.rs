use itertools::Itertools;
use std::collections::HashMap;

pub(crate) struct Pulse {
    pub(crate) source_name: String,
    pub(crate) destination_name: String,
    pub(crate) high: bool,
}

pub(crate) enum Variant {
    FlipFlop { on: bool },
    Conjunction { inputs: HashMap<String, bool> },
    Broadcast,
    Untyped,
}

pub(crate) struct Module {
    pub(crate) name: String, // TODO: remove, this is redundant
    pub(crate) destination_names: Vec<String>,
    pub(crate) variant: Variant,
}

impl Module {
    pub(crate) fn from_line(line: &str) -> (String, Module) {
        let (type_name, destinations_str) = line.split(" -> ").next_tuple().unwrap();
        let destinations = destinations_str
            .split(", ")
            .map(|s| s.to_string())
            .collect::<Vec<_>>();
        if type_name == "broadcaster" {
            (
                type_name.to_string(),
                Module {
                    name: type_name.to_string(),
                    destination_names: destinations,
                    variant: Variant::Broadcast,
                },
            )
        } else if let Some(name) = type_name.strip_prefix('%') {
            (
                name.to_string(),
                Module {
                    name: name.to_string(),
                    destination_names: destinations,
                    variant: Variant::FlipFlop { on: false },
                },
            )
        } else if let Some(name) = type_name.strip_prefix('&') {
            (
                name.to_string(),
                Module {
                    name: name.to_string(),
                    destination_names: destinations,
                    variant: Variant::Conjunction {
                        inputs: HashMap::new(),
                    },
                },
            )
        } else {
            unreachable!()
        }
    }

    // pub(crate) fn shrink_to_fit(&mut self) {
    //     self.name.shrink_to_fit();
    //     for destination_name in self.destination_names.iter_mut() {
    //         destination_name.shrink_to_fit();
    //     }
    //     self.destination_names.shrink_to_fit();
    //     if let Variant::Conjunction { ref mut inputs } = self.variant {
    //         // for source_name in inputs.keys_mut() {
    //         //     source_name.shrink_to_fit();
    //         // }
    //         inputs.shrink_to_fit();
    //     }
    // }

    pub(crate) fn tick(&mut self, pulse: &Pulse) -> Vec<Pulse> {
        assert!(pulse.destination_name == self.name);
        match &mut self.variant {
            Variant::FlipFlop { on } => {
                if pulse.high {
                    Vec::new()
                    // iter::empty()
                } else {
                    *on = !(*on);
                    self.destination_names
                        .iter()
                        .map(|destination_name| Pulse {
                            source_name: self.name.to_string(),
                            destination_name: destination_name.to_string(),
                            high: *on,
                        })
                        .collect()
                }
            }
            Variant::Conjunction { inputs } => {
                assert!(inputs.contains_key(&pulse.source_name)); // this is probably redundant with insert().unwrap()
                inputs
                    .insert(pulse.source_name.to_string(), pulse.high)
                    .unwrap();
                let all_high = inputs.values().all(|b| *b);
                self.destination_names
                    .iter()
                    .map(|destination_name| Pulse {
                        source_name: self.name.to_string(),
                        destination_name: destination_name.to_string(),
                        high: !all_high,
                    })
                    .collect()
            }
            Variant::Broadcast => self
                .destination_names
                .iter()
                .map(|destination_name| Pulse {
                    source_name: self.name.to_string(),
                    destination_name: destination_name.to_string(),
                    high: pulse.high,
                })
                .collect(),
            Variant::Untyped => Vec::new(),
        }
    }

    fn ticked(&self) -> (Module, Vec<Pulse>) {
        todo!()
    }
}
