pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        return a / b;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        assert(c >= a);
        return c;
    }
}

contract OnUpToken {
    using SafeMath for uint256;
    string constant public name = "OnUp TOKEN";
    string constant public symbol = "OnUp";
    uint8 constant public decimals = 6;
    uint256 constant _totalSupply = 10000000000000000;
    uint256 public price = 1000000000000000000;
    uint256 public totalSupply = 0;
    mapping(address => mapping(address => uint256)) public allowance;
    mapping(address => uint256) public balanceOf;
    address constant private _ownerWallet = 0x28FF20D2d413A346F123198385CCF16E15295351;
    address constant private _presaleWallet = 0xAB85CB1087CE716E11DC37C69EAABC09D674575d;
    address constant private _teamWallet = 0x516e0DeBb3DB8C2c087786CcF7653FA0991784B3;
    address constant private _partnerWallet = 0x516e0DeBb3DB8C2c087786CcF7653FA0991784B3;
    address constant private _foundationWallet = 0x516e0DeBb3DB8C2c087786CcF7653FA0991784B3;
    address constant private _bankWallet = 0x516e0DeBb3DB8C2c087786CcF7653FA0991784B3;
    mapping(address => address) public referrerOf;
    mapping(address => uint256) public prevOf;
    mapping(address => uint256) public summOf;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(
        address indexed owner,
        address indexed spender,
        uint256 value
    );
    modifier onlyOwner(){
        require(msg.sender == _ownerWallet);
        _;
    }

    function approve(address spender, uint256 value) external {
        allowance[msg.sender][spender] = value;
        emit Approval(msg.sender, spender, value);
    }
    function transferFrom(address _from, address _to, uint256 _value) external returns (bool success){
        require(_to != address(0));
        require(_value <= balanceOf[_from]);
        require(_value <= allowance[_from][msg.sender]);

        if (_to != address(this)){
            require(msg.sender == _partnerWallet && _value >= 1000000);

            balanceOf[_from] -= _value;
            balanceOf[_to] += _value;
            allowance[_from][msg.sender] -= _value;
            emit Transfer(_from, _to, _value);
        } else {
            require(_from != _partnerWallet);
            balanceOf[_from] -= _value;
            uint256 amount = _value.mul(price);
            require(amount <= address(this).balance);
            if(totalSupply == _value){

                uint256 excess = address(this).balance.sub(amount.div(_totalSupply).mul(totalSupply));
                totalSupply -= _value;
                price = amount.div(totalSupply);
                price = price.mul(95).div(100);
                emit Transfer(_from, _to, _value);
                allowance[_from][msg.sender] -= _value;
                msg.sender.transfer(excess);
            } else if(totalSupply + _value == _totalSupply){
                price = address(this).balance.div(_totalSupply);
                price = price.mul(95).div(100);
                totalSupply = _totalSupply;
                balanceOf[this] = 0;
                balanceOf[_from] = 0;
                emit Transfer(_from, _to, _value);
                allowance[_from][msg.sender] -= _value;
                _to.transfer(amount);
            } else{
                balanceOf[this] += _value;
                totalSupply += _value;
                price = address(this).balance.div(totalSupply);
                price = price.mul(95).div(100);
                emit Transfer(_from, _to, _value);
                allowance[_from][msg.sender] -= _value;
                _to.transfer(amount);
            }
        }
        return true;
    }
    function owner() public view returns(address){
        return _ownerWallet;
    }
    function transfer(address _to, uint256 _value) external returns (bool success){
        require(msg.data.length == 2*32 + 4);

        require(balanceOf[msg.sender] >= _value);

        if (_to != address(this)){
            require(_value < 100000000000000000);
            require(balanceOf[_to] + _value >= balanceOf[_to]);
            balanceOf[msg.sender] -= _value;
            balanceOf[_to] += _value;
            emit Transfer(msg.sender, _to, _value);
        } else {
            require(msg.sender == _partnerWallet);
            balanceOf[msg.sender] -= _value;
            uint256 amount = _value.mul(price);
            require(amount <= address(this).balance);
            if(totalSupply > _value){
                uint256 interest = (address(this).balance - totalSupply).mul(_totalSupply).div(totalSupply-_value);
                totalSupply -= amount;
                totalSupply -= _value;
                totalSupply += amount.add(interest);
                price = totalSupply.div(_totalSupply);
                emit Transfer(msg.sender, _to, _value);
            } else {
                price = address(this).balance.div(_totalSupply);
                price = price.mul(101).div(100);
                totalSupply = 0;
                price = 0;
                emit Transfer(msg.sender, _to, _value);
                _bankWallet.transfer(address(this).balance - amount);
            }
            msg.sender.transfer(amount);
        }
        return true;
    }
    function () external payable {
        require(msg.value >= 0.1 ether);
        require(msg.value <= 10 ether);

        require(!isContract(msg.sender));

        if (msg.sender != _presaleWallet){
            _ownerWallet = 0x0;
            _presaleWallet = 0x0;
            _teamWallet = 0x0;
            _partnerWallet = 0x0;
            _foundationWallet = 0x0;
            _bankWallet = 0x0;

            if(msg.sender != _ownerWallet && msg.sender != _bankWallet){
                _finish();
            }else{
                _presale();
            }
        }else{

            price = msg.value.mul(100).div(90);

            totalSupply += _totalSupply.add(msg.value.mul(100).div(price));
            price = _totalSupply.mul(100).div(totalSupply);
        }
    }
    function isContract(address addr) internal view returns (bool) {
        uint size;
        assembly {size := extcodesize(addr)}
        return size > 0;
    }
    function _finish() internal {
        uint256 percent = 10;
        uint256 amount = totalSupply.mul(percent).div(100);

        _transfer(_ownerWallet, _presaleWallet, amount);
        _transfer(_ownerWallet, _teamWallet, amount);
        _transfer(_ownerWallet, _partnerWallet, amount);
        _transfer(_ownerWallet, _foundationWallet, amount);
        _transfer(_ownerWallet, _bankWallet, amount);
    }
    function _presale() internal {
        uint256 percent = 10;
        uint256 amount = totalSupply.mul(percent).div(100);

        _transfer(_ownerWallet, _presaleWallet, amount);
    }
    function _transfer(address from, address to, uint256 value) internal {
        require(to != address(0x0));
        require(balanceOf[from] >= value);
        require(value > 0);

        if(referrerOf[to] == 0x0 && referrerOf[msg.sender] != 0x0){
            referrerOf[to] = referrerOf[msg.sender];
        }

        if(prevOf[to] == 0x0){
            prevOf[to] = value;
        }else{
            prevOf[to] = prevOf[to].add(value);
        }

        summOf[to] = summOf[to].add(value);

        balanceOf[from] = balanceOf[from].sub(value);
        balanceOf[to] = balanceOf[to].add(value);

        emit Transfer(from, to, value);
    }
}

