pragma solidity ^0.4.11;

library SafeMath {

    function mul(uint256 a, uint256 b) internal constant returns (uint256) {
        uint256 c = a * b;
        assert(a == 0 || c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal constant returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal constant returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal constant returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract UpgradeAgent {
    uint256 public originalSupply;
    bool public frozen = false;
    function UpgradeAgent( uint256 _originalSupply ) {
        originalSupply = _originalSupply;
    }
    function isUpgradeAgent() public constant returns (bool) {
        return true;
    }
    function upgradeFrom(address _from, uint256 _value) public;
    function freezeTransfer() public;
    function unfreezeTransfer() public;
}

contract UpgradeMaster {
    address public upgradeAgent;
    bool public frozen = false;
    function UpgradeMaster(address _upgradeAgent) {
        upgradeAgent = _upgradeAgent;
    }
    function isUpgradeMaster() public constant returns (bool) {
        return true;
    }
    function setUpgradeAgent(address agent) public;
    function freezeTransfer() public;
    function unfreezeTransfer() public;
}

contract Token {
    using SafeMath for uint256;
    address public owner;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    UpgradeMaster public upgradeMaster;
    UpgradeAgent public upgradeAgent;
    bool public isUpgradable = true;
    uint256 public totalUpgraded;
    bool public isTradable = true;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event Upgrade(address indexed _from, address indexed _to, uint256 _value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
    event FreezeTransfer();
    event FrozenUpgrade();

    function approve(address _spender, uint256 _value) returns (bool success) {
        require(isTradable);

        return super.approve(_spender, _value);
    }
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {
        require(isTradable);
        return super.transferFrom(_from, _to, _value);
    }
    function forceUpgrade(address[] _upgraders) external onlyOwner {
        if (!isUpgradable) throw;
        for (uint i = 0; i < _upgraders.length; i++) {
            address upgrader = _upgraders[i];
            uint256 amount = balanceOf[upgrader];
            if (amount > 0) {
                balanceOf[upgrader] = balanceOf[upgrader].sub(amount);
                totalSupply = totalSupply.sub(amount);
                totalUpgraded = totalUpgraded.add(amount);
                if(!upgradeAgent.upgradeFrom(upgrader, amount)){
                    Upgrade(upgrader, upgradeAgent, amount);
                }
            }
        }
    }
    function decreaseApproval (address _spender, uint _subtractedValue)
        returns (bool success) {
        if (!isTradable) throw;
        uint oldValue = allowance[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowance[msg.sender][_spender] = 0;
        } else {
            allowance[msg.sender][_spender] = oldValue.sub(_subtractedValue);
        }
        Approval(msg.sender, _spender, allowance[msg.sender][_spender]);
        return true;
    }
    function changeTokenInformation(string _name, string _symbol) onlyOwner {
        name = _name;
        symbol = _symbol;
        ChangeTokenInformation(name, symbol);
    }
    function ChangeTokenInformation(string _name, string _symbol) constant returns (string, string) {}
    function transferToContract(address _to, uint256 _value) returns (bool success) {
        require(isTradable);
        require(_value > 0);

        balanceOf[msg.sender] = balanceOf[msg.sender].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);
        if(!upgradeAgent.upgradeFrom(msg.sender, _value)) throw;
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function freezeTransfer() onlyOwner {
        isTradable = false;
        FreezeTransfer();
    }
    function changeUpgradeAgent(address agent) onlyOwner {
        require(totalUpgraded == 0);
        upgradeAgent = UpgradeAgent(agent);

        if(!upgradeAgent.isUpgradeAgent()) throw;
        Upgrade(upgradeAgent);
    }
    function transfer(address _to, uint256 _value) returns (bool success) {
        require(isTradable);
        return super.transfer(_to, _value);
    }
    function freezeUpgrade() onlyOwner {
        upgradeMaster.freezeTransfer();
        FrozenUpgrade();
    }
    function unfreezeTransfer() onlyOwner {
        isTradable = true;
        UnfreezeTransfer();
    }
    function UnfreezeTransfer() internal {
        Transfer(this, msg.sender, balanceOf[this]);
    }
    function upgrade() external {
        require(upgradeAgent != 0x0);
        uint256 value = balanceOf[msg.sender];
        require(value > 0);

        doUpgrade(msg.sender, value);
    }
    function doUpgrade(address _from, uint256 _value) private {
        balanceOf[_from] = balanceOf[_from].sub(_value);
        totalSupply = totalSupply.sub(_value);
        totalUpgraded = totalUpgraded.add(_value);
        if (!upgradeAgent.upgradeFrom(_from, _value)) {
            Upgrade(_from, upgradeAgent, _value);
            throw;
        }
    }
    function increaseApproval (address _spender, uint _addedValue)
        returns (bool success) {
        require(isTradable);

        return super.increaseApproval(_spender, _addedValue);
    }
    function changeUpgradeMaster(address master) onlyOwner {
        require(master != 0x0);
        upgradeMaster = UpgradeMaster(master);
        Upgrade(upgradeMaster);
    }
    function transferOwnership(address newOwner) onlyOwner {
        require(newOwner != address(0));
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function unfreezeUpgrade() onlyOwner {
        upgradeMaster.unfreezeTransfer();
        FrozenUpgraded(false);
    }
    function FrozenUpgraded(bool _frozen) internal returns (bool) {
        frozen = _frozen;
        return frozen;
    }
}

