pragma solidity ^0.4.24;

contract OmegaSpin {
    address public owner;
    uint public lastUpdate;
    int public currentVelocity;
    int public currentDisplacement;
    int public largestPro;
    int public largestRetro;
    uint public decayRate;
    uint public omegaPerEther;
    event Spin(
        int velocity,
        int displacement,
        uint timestamp
    );
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function withdraw(uint amount) external onlyOwner {
        owner.transfer(amount);
    }
    function getCurrentVelocity()
        public
        view
        returns (int)
    {
        if (largestPro == 0) {
            return currentVelocity;
        } else if (currentVelocity <= 0) {
            return 0;
        } else {
            int newVelocity = currentVelocity + (deltaTime() * largestPro / 1 ether);

            if ((newVelocity >= 0 && newVelocity < currentVelocity) || (newVelocity < 0 && newVelocity > currentVelocity)) {
                return 0;
            }

            return newVelocity;
        }
    }
    function deltaTime() public view returns (uint) {
        return block.timestamp - lastUpdate;
    }
    function getCurrentDisplacement()
    public
    view
    returns (int)
    {
        return currentDisplacement + ((deltaTime() * largestPro) / 2);
    }
    function withdrawAll()
        public
        onlyOwner
    {
        withdraw(address(this).balance);
    }
    function transferOwnership(address newOwner) public onlyOwner {
        owner = newOwner;
    }
    function spin(int _proOrRetro) external payable {
        require(_proOrRetro == -1 || _proOrRetro == 1);

        int proOrRetroWei = _proOrRetro * msg.value * int(decayRate) / 1 ether;

        currentVelocity += proOrRetroWei;
        currentDisplacement = getCurrentDisplacement();

        if (currentVelocity < 0 && currentVelocity + proOrRetroWei > 0){
            largestRetro = 0;
        } else if (currentVelocity > 0 && currentVelocity + proOrRetroWei < 0){
            largestPro = 0;
        }

        emit Spin(proOrRetro, currentVelocity, now);
        lastUpdate = now;
    }
}

