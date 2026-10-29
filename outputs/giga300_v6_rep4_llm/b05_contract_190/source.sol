pragma solidity ^0.4.18;

contract ERC20Basic {
    function totalSupply() public view returns (uint256);
    function balanceOf(address who) public view returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
}

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }
        uint256 c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract ReserveManager {
    address public creator;
    mapping (address => bool) public admins;
    bool public enabled = false;
    ERC20Token public tokenContract;
    Formula public formulaContract;
    uint256 public fee = 10000;
    uint256 public weight = 10000;
    uint256 public issuedSupplyRatio = 10000;
    uint256 public collectedFees = 0;
    uint256 public virtualReserveBalance = 0;
    event AdminGranted(address adminAddress);
    event AdminRevoked(address adminAddress);
    event Enabled();
    event Disabled();
    event FeeSet(uint256 newFee);
    event WeightSet(uint256 newWeight);
    event IssuedSupplyRatioSet(uint256 newIssuedSupplyRatio);
    event CollectedFeesWithdrawn(uint256 amount);
    event VirtualReserveBalanceSet(uint256 newVirtualReserveBalance);
    modifier onlyCreator() {
        require(msg.sender == creator);
        _;
    }
    modifier onlyAdmins() {
        require(admins[msg.sender]);
        _;
    }
    modifier whenEnabled() {
        require(enabled);
        _;
    }
    modifier whenDisabled() {
        require(!enabled);
        _;
    }
}

contract ERC20 is ERC20Basic {
    function allowance(address owner, address spender) public view returns (uint256);
    function transferFrom(address from, address to, uint256 value) public returns (bool);
    function approve(address spender, uint256 value) public returns (bool);
    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract BasicToken is ERC20Basic {
    using SafeMath for uint256;

    mapping(address => uint256) balances;

    uint256 totalSupply_;

    function totalSupply() public view returns (uint256) {
        return totalSupply_;
    }

    function transfer(address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_value <= balances[msg.sender]);

        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }

    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }

}

contract StandardToken is ERC20, BasicToken {
    mapping (address => mapping (address => uint256)) internal allowed;

    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_value <= balances[_from]);
        require(_value <= allowed[_from][msg.sender]);

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        Transfer(_from, _to, _value);
        return true;
    }
    function approve(address _spender, uint256 _value) public returns (bool) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256) {
        return allowed[_owner][_spender];
    }
    function increaseApproval(address _spender, uint _addedValue) public returns (bool) {
        allowed[msg.sender][_spender] = allowed[msg.sender][_spender].add(_addedValue);
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function decreaseApproval(address _spender, uint _subtractedValue) public returns (bool) {
        uint oldValue = allowed[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowed[msg.sender][_spender] = 0;
        } else {
            allowed[msg.sender][_spender] = oldValue.sub(_subtractedValue);
        }
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function disable() external onlyAdmins onlyCreator {
        enabled = false;
    }
    function withdrawTokens(uint256 amount) external onlyCreator {
        tokenContract.transfer(msg.sender, amount);
    }
    function grantAdmin(address adminAddress) external onlyCreator {
        _grantAdmin(adminAddress);
    }
    function _grantAdmin(address adminAddress) internal {
        admins[adminAddress] = true;
        AdminGranted(adminAddress);
    }
    function withdrawEther(uint256 amount) external onlyCreator {
        msg.sender.transfer(amount);
    }
    function sellOneStep(uint256 tokensToSell, uint256 minEthToReceive, address beneficiary) external whenEnabled {
        require(tokensToSell > 0);

        uint256 ethReceived = formulaContract.getSalePrice(tokensToSell).mul(tokensToSell).div(1 ether);

        require(ethReceived >= minEthToReceive);

        tokenContract.transferFrom(msg.sender, this, tokensToSell);

        msg.sender.transfer(ethReceived);

        emit SellOneStep(tokensToSell, ethReceived, beneficiary);
    }
    function setFee(uint256 _fee) external onlyAdmins {
        require((_fee >= 0) && (_fee <= 100000));
        fee = _fee;
    }
    function getReserveBalances() public view returns (uint256 reserveBalance, uint256 etherBalance) {
        reserveBalance = tokenContract.balanceOf(this);
        etherBalance = this.balance + virtualReserveBalance;
    }
    function receiveApproval(address _spender, uint256 _tokensToSell, address _tokenHolder, bytes _data) public {
        sellOneStep(_tokensToSell, 0, _tokenHolder);
    }
    function depositEther() external payable onlyCreator {}
    function enable() external onlyAdmins onlyCreator {
        enabled = true;
    }
    function changeOwner(address newOwner) external onlyCreator {
        creator = newOwner;
    }
    function extractFees(uint256 amount) external onlyAdmins {
        require(amount <= collectedFees);

        msg.sender.transfer(amount);
    }
    function setVirtualReserveBalance(uint256 _newVirtualReserveBalance) external onlyAdmins {
        weight = _newVirtualReserveBalance;
    }
    function getPurchasePrice(uint256 _amountToBuy) constant public returns (uint256) {
        uint256 reserveBalance = formulaContract.getReserveBalance();

        uint256 fees = 0;

        if (fee > 0 && _amountToBuy > 0) {
            fees = _amountToBuy.mul(fee).div(100000);

            if (fees > 0) {
                fees = fees.mul(issuedSupplyRatio).div(100000);
            }
        }

        uint256 price = 0;

        if (reserveBalance > 0) {
            price = _amountToBuy.mul(100000).mul(weight).div(reserveBalance).div(issuedSupplyRatio);
        }

        return price.add(fees);
    }
    function setissuedSupplyRatio(uint256 _newIssuedSupplyRatio) external onlyAdmins {
        require(_newIssuedSupplyRatio > 0);
        issuedSupplyRatio = _newIssuedSupplyRatio;
    }
    function sell(uint256 tokensToSell, uint256 minEthToReceive) public whenEnabled {
        require(tokensToSell > 0);

        uint256 ethReceived = formulaContract.getSalePrice(tokensToSell);

        require(ethReceived >= minEthToReceive);

        tokenContract.transfer(this, tokensToSell);

        msg.sender.transfer(ethReceived);
    }
    function buy(uint256 _amount) payable public whenEnabled {
        require(msg.value >= getPurchasePrice(_amount));

        uint256 fees = msg.value.mul(fee).div(100000);

        collectedFees = collectedFees.add(fees);

        uint256 tokensToMint = _amount.mul(1 ether).mul(10000).div(formulaContract.getPurchasePrice(_amount)).div(issuedSupplyRatio);

        tokenContract.mint(this, tokensToMint);

        tokenContract.transfer(msg.sender, tokensToMint);

        if (!msg.sender.send(msg.value.sub(fees))) {
            revert();
        }
    }
    function depositTokens(uint256 amount) external onlyCreator {
        tokenContract.transferFrom(msg.sender, this, amount);
    }
    function setReserveWeight(uint256 _weight) external onlyAdmins {
        require((_weight > 0) && (_weight <= 100000));
        weight = _weight;
    }
    function getSalePrice(uint256 tokensToSell) constant public returns (uint256 ethReceived) {
        uint256 reserveBalance = tokenContract.balanceOf(this);

        uint256 price = formulaContract.getSalePrice(
            tokensToSell,
            reserveBalance,
            this.balance + collectedFees
        );

        uint256 feeAmount = price * weight / 1000000;

        if (price - feeAmount > this.balance) {
            return this.balance;
        } else {
            return price - feeAmount;
        }
    }
    function revokeAdminStatus(address adminAddress) external onlyCreator {
        admins[adminAddress] = false;
    }
}

contract ERC20Token is StandardToken, Ownable {

    string public name;
    string public symbol;
    uint8 public decimals;

    function ERC20Token(string _name, string _symbol, uint8 _decimals) public {
        name = _name;
        symbol = _symbol;
        decimals = _decimals;
    }

}

