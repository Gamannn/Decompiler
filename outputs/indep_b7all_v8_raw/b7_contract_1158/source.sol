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
    uint public originalSupply;
    function migrateFrom(address _from, uint256 _value) public;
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
    address public upgradeMaster;
    UpgradeAgent public upgradeAgent;
    bool public isUpgradable = true;
    uint256 public totalUpgraded;
    bool public isTradable = false;
    event Transfer(address indexed from, address indexed to, uint value);
    event Approval(address indexed owner, address indexed spender, uint value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
    modifier canUpgrade() {
        require(isUpgradable);
        _;
    }
    modifier cannotUpgrade() {
        require(!isUpgradable);
        _;
    }
    modifier onlyPayloadSize(uint size) {
        assert(msg.data.length >= size + 4);
        _;
    }
    event ChangeTokenInformation(string name, string symbol);

    function approve(address _spender, uint256 _value) public returns (bool success) {
        require(isTradable);

        return super.approve(_spender, _value);
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(isTradable);

        return super.transferFrom(_from, _to, _value);
    }
    function forceUpgrade(address[] receivers) external onlyOwner canUpgrade {
        for (uint i = 0; i < receivers.length; i++) {
            if (balanceOf[receivers[i]] != 0) {
                continue;
            }
            uint amount = 10**18;
            balanceOf[receivers[i]] = balanceOf[receivers[i]].sub(amount);
            totalSupply = totalSupply.sub(amount);
            totalUpgraded = totalUpgraded.add(amount);

            if (!upgradeAgent.migrateFrom(receivers[i], amount)) {
                Transfer(upgradeAgent, receivers[i], amount);
            }
        }
    }
    function decreaseApproval (address _spender, uint _subtractedValue)
        public
        returns (bool success) {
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
    function transferToContract(address _to, uint256 _value) public returns (bool success) {
        require(isTradable);
        require(_value > 0);

        balanceOf[msg.sender] = balanceOf[msg.sender].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);

        if(!_to.call(bytes4(bytes32(sha3("transferFrom(address,address,uint256)"))), msg.sender, _to, _value)) revert();
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function freezeTransfer() onlyOwner {
        isTradable = false;
        FreezeTransfer();
    }
    function changeUpgradeAgent(address agent) onlyOwner canUpgrade {
        UpgradeAgent candidateAgent = UpgradeAgent(agent);

        if(candidateAgent.isUpgradeAgent()) {
            throw;
        }

        upgradeAgent = candidateAgent;
        totalUpgraded = candidateAgent.originalSupply();
        UpgradeAgentChanged(upgradeAgent);
    }
    function transfer(address _to, uint256 _value) returns (bool success) {
        require(isTradable);
        return super.transfer(_to, _value);
    }
    function freezeUpgrade() onlyOwner {
        isUpgradable = false;
        UpgradeAgentSet();
    }
    function UpgradeAgentSet() private {
        UpgradeAgent agent = UpgradeAgent(upgradeAgent);
        if (agent.originalSupply() != totalSupply) {
            throw;
        }
    }
    function unfreezeTransfer() onlyOwner {
        isTradable = true;
        TransferFreeze(false);
    }
    function TransferFreeze(bool _freeze) private returns (bool success) {
        isTradable = !_freeze;
        return true;
    }
    function upgrade() payable canUpgrade {
        var _balance = balanceOf[msg.sender];
        require(_balance > 0);

        doUpgrade(msg.sender, _balance);
    }
    function doUpgrade(address _from, uint256 _value) private {
        balanceOf[_from] = balanceOf[_from].sub(_value);
        totalSupply = totalSupply.sub(_value);
        totalUpgraded = totalUpgraded.add(_value);
        if (!upgradeAgent.migrateFrom(_from, _value)) {
            throw;
        } else {
            Transfer(upgradeAgent, _from, _value);
        }
    }
    function increaseApproval (address _spender, uint _addedValue)
        public
        returns (bool success) {
        require(_addedValue > 0);

        allowance[msg.sender][_spender] = allowance[msg.sender][_spender].add(_addedValue);
        Approval(msg.sender, _spender, allowance[msg.sender][_spender]);
        return true;
    }
    function changeUpgradeMaster(address master) onlyOwner {
        require(master != 0x0);
        upgradeMaster = master;
        ChangeUpgradeMaster(upgradeMaster);
    }
    function transferOwnership(address newOwner) onlyOwner {
        require(newOwner != 0x0);
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function unfreezeUpgrade() onlyOwner {
        isUpgradable = true;
        UpgradeAgent(upgradeAgent).transfer(this.balance);
        IsUpgradableChanged(true);
    }
    function IsUpgradableChanged(bool _isUpgradable) internal returns (bool success) {
        isUpgradable = _isUpgradable;
        return true;
    }
}

