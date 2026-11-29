use std::{
    collections::{HashMap, HashSet, VecDeque},
    fs, path,
};

use types::*;

mod types;

// TODO: instead of String, use &'a str

struct Modules {
    // pulses: VecDeque<Pulse>,
    modules: HashMap<String, Module>,
    target_name: String,
    target_high: bool,
}

impl Modules {
    fn from_path(path: &path::Path, target_name: &str, target_high: bool) -> Modules {
        let mut modules = fs::read_to_string(path)
            .unwrap()
            .split('\n')
            .map(Module::from_line)
            .collect::<HashMap<String, Module>>();

        // find and insert the untyped modules
        let mut untyped_names = HashSet::<String>::new();
        for source in modules.values() {
            for destination_name in &source.destination_names {
                if !modules.contains_key(destination_name) {
                    assert!(destination_name == "output" || destination_name == "rx");
                    untyped_names.insert(destination_name.to_string());
                }
            }
        }
        for untyped_name in untyped_names {
            assert!(modules
                .insert(
                    untyped_name.to_string(),
                    Module {
                        name: untyped_name.to_string(),
                        destination_names: Vec::new(),
                        variant: Variant::Untyped,
                    },
                )
                .is_none());
        }

        // initialize Conjunction dicts to have their inputs
        for (source_name, destination_name) in modules
            .iter()
            .flat_map(|(source_name, source)| {
                source
                    .destination_names
                    .iter()
                    .map(|destination_name| (source_name.to_string(), destination_name.to_string()))
            })
            .collect::<Vec<_>>()
        {
            if let Variant::Conjunction { ref mut inputs } =
                modules.get_mut(&destination_name).unwrap().variant
            {
                assert!(inputs.insert(source_name.to_string(), false).is_none());
            }
        }

        // // shrink to fit
        // for module in modules.values_mut() {
        //     module.shrink_to_fit();
        // }
        // println!("modules.capacity(){}", modules.capacity());
        // println!("modules.len(){}", modules.len());
        // modules.shrink_to_fit();
        // println!("modules.capacity(){}", modules.capacity());
        // println!("modules.len(){}", modules.len());
        // TODO: target_name shrink_to_fit()?
        // assert_eq!(target_name.to_string().capacity(), target_name.len());

        Modules {
            modules,
            target_name: target_name.to_string(),
            target_high,
        }
    }

    // returns whether the target was met
    // fn tick(&mut self, pulses: &mut VecDeque<Pulse>) -> bool {}

    // not doing this because dealing with hashing pulses is annoying
    // fn ticked(self, pulses: &VecDeque<Pulse>) -> (Modules, VecDeque<Pulse>, bool) {
    //     todo!()
    // }

    // returns whether the target was ever met
    fn button_push(&mut self) -> bool {
        let mut pulses = VecDeque::new();
        pulses.push_back(Pulse {
            source_name: "button".to_string(),
            destination_name: "broadcaster".to_string(),
            high: false,
        });
        let mut ret = false;
        while !pulses.is_empty() {
            let pulse = pulses.pop_front().unwrap();
            let module = self.modules.get_mut(&pulse.destination_name).unwrap();
            if matches!(module.variant, Variant::Untyped) && self.target_high == pulse.high {
                ret = true;
            }
            pulses.extend(module.tick(&pulse));
        }
        ret
    }

    fn button_pushed(&self) -> (Modules, bool) {
        todo!()
    }

    // returns the number of pushes until the target is ever met
    fn push_until(&mut self) -> u32 {
        for count in 1.. {
            if self.button_push() {
                // TODO: try using (cached) button_pushed
                return count;
            }
        }
        unreachable!()
    }

    fn pushed_until(&self) -> (Module, u32) {
        todo!()
    }
}

fn main() {
    let mut modules = Modules::from_path(path::Path::new("./input.txt"), "rx", false);
}
