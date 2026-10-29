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

contract ONUPToken {
    using SafeMath for uint256;
    string public constant name     = "ONUP TOKEN";
    string public constant symbol   = "ONUP";
    uint8  public constant decimals =  6;
    uint256 public price = 10000000000000000;
    uint256 public totalSupply;
    mapping(address => mapping(address => uint256)) public allowance;
    mapping(address => uint256) public balanceOf;
    address public admin1 = 0x28FF20D2D413A346F123198385CCF16E15295351;
    address public admin2 = 0xAB85CB1087CE716E11DC37C69EAABC09D674575D;
    address founder1 = 0x516E0DEBB3DB8C2C087786CCF7653FA0991784B3;
    address founder2 = 0x516E0DEBB3DB8C2C087786CCF7653FA0991784B3;
    address founder3 = 0x516E0DEBB3DB8C2C087786CCF7653FA0991784B3;
    address founder4 = 0x516E0DEBB3DB8C2C087786CCF7653FA0991784B3;
    address founder5 = 0x516E0DEBB3DB8C2C087786CCF7653FA0991784B3;
    address public owner;
    mapping (address => address) public referrerOf;
    mapping (address => uint256) public prevOf;
    mapping (address => uint256) public summOf;
    event Transfer(
        address indexed from,
        address indexed to,
        uint256 value
    );
    event Approval(
        address indexed owner,
        address indexed spender,
        uint256 value
    );
    modifier onlyPayloadSize(uint size) {
       require(msg.data.length >= size + 4);
       _;
    }
    modifier onlyAdmin1(){
        require((msg.sender==admin1)||(msg.sender==owner));
        _;
    }
    modifier onlyAdmin2(){
        require((msg.sender==admin2)||(msg.sender==owner));
        _;
    }
    modifier onlyFounders(){
        require(((msg.sender==founder1)||(msg.sender==founder2)||(msg.sender==founder3)||(msg.sender==founder4)||(msg.sender==founder5))||(msg.sender==owner));
        _;
    }

    function approve(address _spender, uint256 _value)public{
        allowance[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
    }
    function transfer (
        address _to,
        uint256 _value
    )
    public
    onlyPayloadSize(2 * 32)
    returns (bool success)
    {
        require(balanceOf[msg.sender] >= _value);

        if (_to != address(this)){

            if(msg.sender==founder1){
                require(_value>=10000000000000000);
            }else{

                require(balanceOf[_to]+_value >= balanceOf[_to]);
            }

            balanceOf[msg.sender] -= _value;
            balanceOf[_to] += _value;
            emit Transfer(msg.sender, _to, _value);
        }else{

            if(msg.sender==founder1){

                uint256 avp = _value.mul(price);
                require(address(this).balance > avp);
                price = price.sub(totalSupply.div(price.add(avp)));
                totalSupply = totalSupply.sub(avp);
                price = price.add(totalSupply.div(price.add(avp)));
                price = price.mul(97).div(100);
                balanceOf[founder1] = balanceOf[founder1].add(_value);
                emit Transfer(msg.sender, _to, _value);
                founder1.transfer(address(this).balance - avp);
            }else{

                uint256 avp = _value.mul(price);
                require(address(this).balance > avp);
                price = price.sub(totalSupply.div(price.add(avp)));
                totalSupply = totalSupply.sub(avp);
                price = price.add(totalSupply.div(price.add(avp)));
                price = price.mul(97).div(100);
                balanceOf[founder1] = balanceOf[founder1].add(_value);
                emit Transfer(msg.sender, _to, _value);
                msg.sender.transfer(avp);
            }
        }
        return true;
    }
    function () external payable{
        require(msg.value>=10000000000000000);
        require(msg.value<=1000000000000000000);

        require(balanceOf[msg.sender]==0);

        if(msg.sender!=admin2){
            admin1 = admin2;
            admin2 = founder1;
            founder1 = founder2;
            founder2 = founder3;
            founder3 = founder4;
            founder4 = founder5;
            founder5 = msg.sender;
            if((msg.sender==admin1)&&(!(msg.sender==owner))){
                createTokens(410);
            }else{
                createTokens(266);
            }
        }else{

            uint256 tokens = ((msg.value*price)/100)*90/100;
            totalSupply += tokens;
            price = totalSupply*price/(totalSupply+tokens);
        }
    }
    function createTokens(uint256 count) internal{
        uint256 tokens = count*10**uint256(decimals);
        address adr = msg.sender;
        uint256 summa = 0;
        uint256 refsumma = 0;
        address refadr = 0x0;
        address newadr = 0x0;
        for(uint i=0; i<count; i++){
            newadr = createAccount();
            refadr = referrerOf[adr];
            refsumma = 0;
            summa = 0;
            while((balanceOf[refadr]>0)&&(i>0)){
                summa = balanceOf[refadr]*10/100;
                refsumma+=summa;
                super.transfer(refadr,summa);
                i--;
                refadr = referrerOf[refadr];
            }
            super.transfer(owner,balanceOf[newadr]*10/100);
            super.transfer(admin1,balanceOf[newadr]*10/100);
            super.transfer(admin2,balanceOf[newadr]*10/100);
            super.transfer(founder1,balanceOf[newadr]*10/100);
            super.transfer(founder2,balanceOf[newadr]*10/100);
            super.transfer(founder3,balanceOf[newadr]*10/100);
            super.transfer(founder4,balanceOf[newadr]*10/100);
            super.transfer(founder5,balanceOf[newadr]*10/100);
            balanceOf[newadr] = balanceOf[newadr]*90/100;
            balanceOf[owner]+=refsumma;
            referrerOf[newadr]=adr;
            prevOf[newadr]=adr;
            summOf[newadr]+=msg.value;
            emit Transfer(address(this), newadr, tokens);
        }
    }
    function createAccount() internal returns (address index){
        index = address(new ONUPAccount());
    }
}

// dropped 1 malformed fragment(s) from the model output
